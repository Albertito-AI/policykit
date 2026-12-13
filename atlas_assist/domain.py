"""Map declared links for a counterfactual review of a RegNav ledger."""

import re

DESCRIPTION = (
    "From a validated fictional ledger, supply each claim's id, review_status and evidence. "
    "Find claims that would lose every pinpointed supporting link if one source were withdrawn."
)
ID = {"type": "string", "minLength": 1, "maxLength": 80}
LINK = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "source_id": ID, "pinpoint": {"type": "string", "maxLength": 256},
        "relation": {"type": "string", "enum": ["supports", "qualifies", "contradicts", "context"]},
    },
    "required": ["source_id", "pinpoint", "relation"],
}
CLAIM = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "id": ID,
        "review_status": {"type": "string", "enum": ["unreviewed", "checked", "contested"]},
        "evidence": {"type": "array", "maxItems": 32, "items": LINK},
    },
    "required": ["id", "review_status", "evidence"],
}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {"claims": {"type": "array", "minItems": 1, "maxItems": 64, "items": CLAIM}},
    "required": ["claims"],
}
EXAMPLE = {"claims": [
    {"id": "CLAIM-timing", "review_status": "contested", "evidence": [
        {"source_id": "SRC-draft-a", "pinpoint": "A.3", "relation": "supports"},
        {"source_id": "SRC-draft-b", "pinpoint": "B.2", "relation": "contradicts"},
    ]},
    {"id": "CLAIM-remedy", "review_status": "unreviewed", "evidence": [
        {"source_id": "SRC-draft-b", "pinpoint": "", "relation": "context"},
    ]},
]}


def analyse(data: dict) -> dict:
    """Distinct source IDs count once even if many passages are cited."""
    claims = data["claims"]
    ids = {claim["id"] for claim in claims}
    sources = {link["source_id"] for c in claims for link in c["evidence"]}
    if len(ids) != len(claims) or ids & sources:
        raise ValueError("Duplicate claim ID or collision between source and claim IDs")
    if any(not re.fullmatch(r"[A-Za-z][A-Za-z0-9._-]{0,79}", key) for key in ids | sources):
        raise ValueError("Invalid ledger identifier")

    dependent, notes = {}, []
    for claim in claims:
        links = claim["evidence"]
        support = {link["source_id"] for link in links
                   if link["relation"] == "supports" and link["pinpoint"].strip()}
        if len(support) == 1:
            source = next(iter(support))
            dependent.setdefault(source, []).append(claim["id"])
        checks = []
        if not support:
            checks.append("Locate direct support with a pinpoint or narrow the claim.")
        if any(not link["pinpoint"].strip() for link in links):
            checks.append("Complete missing locations.")
        relations = {link["relation"] for link in links}
        if "contradicts" in relations or claim["review_status"] == "contested":
            checks.append("Inspect the dispute and any recorded resolution.")
        if "qualifies" in relations:
            checks.append("Retain the qualification when restating the claim.")
        notes.append({"id": claim["id"], "declared_review": claim["review_status"],
                      "pinpointed_support_source_count": len(support), "checks": checks})

    order = sorted(dependent, key=lambda sid: (-len(dependent[sid]), sid))
    return {
        "sole_pinpointed_support": [
            {"source_id": sid, "claim_ids": sorted(dependent[sid])} for sid in order
        ],
        "claims": notes,
        "scope": "Declared links only. Distinct IDs do not establish independence. "
                 "No source reading, legal verification or review status change.",
    }
