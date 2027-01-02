"""Show how a temporary fictional change disappears in endpoint-only checks."""
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from regnav_evidence.history import compare_history, history_report
from regnav_evidence.validation import load_ledger


def main():
    original = Path(__file__).with_name("synthetic_ledger.json")
    changed = copy.deepcopy(load_ledger(original))
    changed["sources"][0]["version"] = "Temporary fictional replacement of Draft A"
    with TemporaryDirectory() as folder:
        replacement = Path(folder) / "middle.json"
        replacement.write_text(json.dumps(changed), encoding="utf-8")
        result = compare_history([original, replacement, original])
    print("Fictional teaching exercise. The last record restores the first.\n")
    print(history_report(result), end="")


if __name__ == "__main__":
    main()
