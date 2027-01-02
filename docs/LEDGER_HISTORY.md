# What changed before a record was restored?

A researcher saves three ledgers. In the second, the recorded version of
Draft A changes. The last ledger restores the original entry. Comparing
only the first and last records misses both transitions.

From a source checkout, run the fictional demonstration.

```sh
python -m examples.history_demo
```

The two affected claims are `CLAIM-logging` and `CLAIM-timing`. Locate
them in the [training ledger](../examples/synthetic_ledger.json). Ask what
each proposition relies on. What original editions would you need to decide
whether the wording or its effect changed? The exercise changes only a
recorded version label. It cannot answer that substantive question.

## Inspect saved snapshots

With two to 100 saved ledger files, supply paths in the order you intend
to examine. The names below stand for your own files.

```sh
python -m regnav_evidence history first.json replacement.json restored.json
python -m regnav_evidence history first.json replacement.json restored.json --json
```

Each adjacent pair follows the existing [comparison rules](quickstart.md#after-editing-a-ledger-compare-saved-snapshots).
Snapshot numbers start at one. The command reports warning counts in this
order. Use `validate` on a particular snapshot to inspect those warnings.
A read or structural error stops the entire report with exit code 1.
Successful comparison returns 0 even when prior reviews need reconsideration.

- `transitions` retains each adjacent change, including additions and removals.
- `endpoint_summary` describes the first-to-last comparison.
- `ids_absent_from_endpoint_changes` identifies source or claim IDs that changed
  along the way but do not appear in that endpoint difference. This includes
  records that appeared temporarily. A continuing change can mask a second
  change to the same ID in this list. Inspect the individual transitions.
- `prior_reviews_flagged_in_any_step` is the union of earlier recheck flags.
  A later declaration cannot erase an observed flag. Removal and reappearance
  are reported separately and do not infer continuity of review.

This command reads local files in the supplied order and leaves them intact.
Use stable snapshots. A file may otherwise change between reads. Retain the
input paths, original documents, capture times and provenance separately.
An ordered comparison cannot prove what was publicly available at a
particular time, detect a missing edition or determine which rule applies.
