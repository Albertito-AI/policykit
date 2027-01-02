"""Trace a sequence of recorded snapshots without inferring legal chronology."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable

from .changes import compare_ledgers, text_report
from .validation import LedgerReadError, load_ledger, validate


MAX_SNAPSHOTS = 100
NOTICE = (
    "Snapshot numbers follow the supplied order. They do not establish publication dates "
    "or the legal effect of an amendment. Reconsider flags are historical prompts. "
    "No review declaration has been changed."
)


def compare_history(paths: Iterable[Path]) -> dict[str, Any]:
    """Read each supplied snapshot once. Keep the first and neighbouring ledgers only."""
    first = previous = None
    transitions = []
    warnings = []
    seen = {"sources": set(), "claims": set()}
    reviewed_changes = set()
    for number, path in enumerate(paths, 1):
        if number > MAX_SNAPSHOTS:
            raise LedgerReadError(f"Supply at most {MAX_SNAPSHOTS} snapshots per history.")
        try:
            current = load_ledger(path)
        except LedgerReadError as exc:
            raise LedgerReadError(f"Snapshot {number}: {exc}") from exc
        checks = validate(current)
        if checks.errors:
            issue = checks.errors[0]
            raise LedgerReadError(f"Snapshot {number}: {issue.code} {issue.path}: {issue.message}")
        warnings.append(len(checks.warnings))
        if previous is None:
            first = previous = current
            continue
        changes = compare_ledgers(previous, current)
        for key in seen:
            seen[key].update(row["id"] for row in changes[key])
        reviewed_changes.update(row["id"] for row in changes["claims"] if row["recheck_prior_review"])
        transitions.append({"before": number - 1, "after": number, "changes": changes})
        previous = current
    if not transitions:
        raise LedgerReadError("Supply at least two snapshots in the order to compare.")
    endpoints = compare_ledgers(first, previous) if len(transitions) > 1 else transitions[0]["changes"]
    hidden = {
        key: sorted(ids.difference(row["id"] for row in endpoints[key]))
        for key, ids in seen.items()
    }
    return {
        "notice": NOTICE,
        "snapshot_warning_counts": warnings,
        "transitions": transitions,
        "endpoint_summary": endpoints["summary"],
        "ids_absent_from_endpoint_changes": hidden,
        "prior_reviews_flagged_in_any_step": sorted(reviewed_changes),
    }


def history_report(result: dict[str, Any]) -> str:
    lines = [result["notice"], "Warnings per snapshot: " +
             ", ".join(str(count) for count in result["snapshot_warning_counts"])]
    for item in result["transitions"]:
        lines.extend(["", f"Snapshot {item['before']} to {item['after']}",
                      text_report(item["changes"]).rstrip()])
    lines.append("\nChanged between snapshots but absent from the first-to-last changes")
    for key, ids in result["ids_absent_from_endpoint_changes"].items():
        lines.append(f"  {key.title()}: " + (", ".join(ids) or "None"))
    lines.append("Prior reviews flagged in any step: " +
                 (", ".join(result["prior_reviews_flagged_in_any_step"]) or "None"))
    return "\n".join(lines) + "\n"
