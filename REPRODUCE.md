# RegNav · Reproducibility exercise

**Two sources assign different filing dates. Which deadline can safely be relied on?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/policykit/tree/90cab1254be1828116387644f55926f5c57ed61b). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Record the instrument, version, effective period and trigger for each date. Identify the governing rule or preserve both readings for review.

**Boundary of the conclusion**
The earliest date may be prudent for planning without resolving the legal issue.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/README.md)
- [docs/quickstart.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/docs/quickstart.md)
- [docs/RESEARCH_STANDARD.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/docs/RESEARCH_STANDARD.md)
- [docs/review_method.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/docs/review_method.md)
- [docs/schema.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/docs/schema.md)
- [docs/LEDGER_HISTORY.md](https://github.com/Albertito-AI/policykit/blob/90cab1254be1828116387644f55926f5c57ed61b/docs/LEDGER_HISTORY.md)

## Compare the workflow

Encode the same three fictional deadline conflicts and one unresolved exception. Replay the cases after changing a priority rule.

Use [Open Policy Agent](https://www.openpolicyagent.org/docs/policy-testing) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Expected decisions, abstentions and unexpected changes across cases.
- **Scope** An agreed rule table fixes the expected answers before either system runs.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
5fe25a317d0014893e0e23cba0dd97523bf84434632caa6708c30bf5ab13c6be  README.md
b7fccaa6a225f577cad9b974f5b6051bf5ccb4f2ab32a312506277389d8162d2  docs/quickstart.md
b11fe925c3289c6c59b3f0b16198a570d93cba7dad440a0dc017b46481e84010  docs/RESEARCH_STANDARD.md
8f7923160e2e2c9826696a3bffd1ae6890072a6daca4d404cd086b38ccaedf19  docs/review_method.md
609f134467aca749974d8200add0dd717fee963df8f6df72ce9a42a58c761164  docs/schema.md
a3f1e64165c468f7b6bc5b962deec554faff2677236c10b00b128605a4fc6bf9  docs/LEDGER_HISTORY.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
