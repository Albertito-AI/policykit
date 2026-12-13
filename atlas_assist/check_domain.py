import unittest
from copy import deepcopy

from domain import analyse, EXAMPLE


class LedgerTests(unittest.TestCase):
    def test_contested_and_missing(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["sole_pinpointed_support"],
                         [{"source_id": "SRC-draft-a", "claim_ids": ["CLAIM-timing"]}])
        self.assertIn("dispute", result["claims"][0]["checks"][0])
        self.assertEqual(result["claims"][1]["pinpointed_support_source_count"], 0)

    def test_duplicate_passages_and_alternative(self):
        data = deepcopy(EXAMPLE)
        links = data["claims"][0]["evidence"]
        links.append(dict(links[0], pinpoint="A.4"))
        self.assertEqual(len(analyse(data)["sole_pinpointed_support"]), 1)
        links.append(dict(links[0], source_id="SRC-other"))
        self.assertEqual(analyse(data)["sole_pinpointed_support"], [])

    def test_collision(self):
        with self.assertRaises(ValueError):
            analyse({"claims": [EXAMPLE["claims"][0]] * 2})
