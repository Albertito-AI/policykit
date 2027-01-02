"""Offline histories of synthetic snapshots."""
import copy
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest

from regnav_evidence.changes import compare_ledgers
from regnav_evidence.cli import main
from regnav_evidence.history import compare_history, history_report
from regnav_evidence.validation import LedgerReadError
from tests.test_changes import fixture


class HistoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.files = [Path(folder.name) / f"{i}.json" for i in range(3)]
        self.initial = fixture()
        self.middle = copy.deepcopy(self.initial)
        self.middle["sources"][0]["version"] = "Temporary revision"
        self.record(self.initial, self.middle, self.initial)

    def record(self, *snapshots):
        for path, value in zip(self.files, snapshots):
            path.write_text(json.dumps(value), encoding="utf-8")

    def test_temporary_source_amendment_retains_both_declarations(self):
        before = [p.read_bytes() for p in self.files]
        result = compare_history(iter(self.files))
        self.assertEqual(result["ids_absent_from_endpoint_changes"],
                         {"claims": ["CLAIM-a"], "sources": ["SRC-a"]})
        self.assertEqual(result["prior_reviews_flagged_in_any_step"], ["CLAIM-a"])
        self.assertEqual(result["endpoint_summary"]["changed_claims"], 0)
        self.assertEqual([s["changes"] for s in result["transitions"]],
                         [compare_ledgers(self.initial, self.middle), compare_ledgers(self.middle, self.initial)])
        self.assertEqual([p.read_bytes() for p in self.files], before)

    def test_removal_then_reappearance_is_visible(self):
        middle = copy.deepcopy(self.initial)
        middle["claims"].pop(0)
        self.record(self.initial, middle)
        result = compare_history(self.files)
        self.assertEqual(result["ids_absent_from_endpoint_changes"]["claims"], ["CLAIM-a"])
        self.assertEqual([item["changes"]["claims"][0]["change"] for item in result["transitions"]],
                         ["removed", "added"])
        self.assertEqual(result["prior_reviews_flagged_in_any_step"], [])

    def test_changed_access_date_does_not_reopen_a_review(self):
        middle = copy.deepcopy(self.initial)
        middle["sources"][0]["accessed"] = "2026-10-21"
        self.record(self.initial, middle)
        result = compare_history(self.files)
        self.assertEqual(result["ids_absent_from_endpoint_changes"], {"claims": [], "sources": ["SRC-a"]})
        self.assertFalse(result["prior_reviews_flagged_in_any_step"])

    def test_two_snapshot_result_agrees_with_compare(self):
        result = compare_history(self.files[:2])
        self.assertEqual(result["endpoint_summary"], compare_ledgers(self.initial, self.middle)["summary"])
        self.assertEqual(result["ids_absent_from_endpoint_changes"], {"claims": [], "sources": []})

    def test_duplicate_link_survives_order_normalisation(self):
        middle = copy.deepcopy(self.initial)
        middle["claims"][0]["evidence"] *= 2
        self.record(self.initial, middle)
        self.assertEqual(compare_history(self.files)["prior_reviews_flagged_in_any_step"], ["CLAIM-a"])

    def test_boundaries(self):
        for paths in ([], self.files[:1], self.files[:1] * 101):
            with self.assertRaises(LedgerReadError):
                compare_history(paths)
        self.assertEqual(len(compare_history(self.files[:1] * 100)["transitions"]), 99)

    def test_invalid_middle_snapshot_yields_no_partial_result(self):
        for payload in ('{"x": 0, "x": 1}', '{}', '{"x":'):
            self.files[1].write_text(payload, encoding="utf-8")
            with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
                self.assertEqual(main(["history", *map(str, self.files), "--json"]), 1)
            self.assertEqual(out.getvalue(), "")
            self.assertIn("Snapshot 2", err.getvalue())

    def test_readable_and_machine_output_agree(self):
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["history", *map(str, self.files), "--json"]), 0)
        machine = json.loads(out.getvalue())
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(main(["history", *map(str, self.files)]), 0)
        self.assertEqual(out.getvalue(), history_report(machine))
        self.assertIn("Snapshot 2 to 3", out.getvalue())
        self.assertNotIn(str(self.files[0]), out.getvalue())
