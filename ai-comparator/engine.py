"""Deterministic, evidence-aware comparison of structured AI claims.

This module does not call models or infer semantic truth. It compares claims
that have been explicitly structured by a caller.
"""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

VERSION = "0.1.0"
VALID_STANCES = {"supports", "opposes", "uncertain", "neutral"}


class ComparisonInputError(ValueError):
    """Raised when comparison input is malformed."""


def _clean(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ComparisonInputError(f"{field} must be a non-empty string")
    return value.strip()


def _topic_key(topic: str) -> str:
    return re.sub(r"\\s+", " ", topic.casefold()).strip()


def compare_responses(responses: list[dict[str, Any]]) -> dict[str, Any]:
    """Compare explicitly structured claims without deciding which model is right."""
    if not isinstance(responses, list) or len(responses) < 2:
        raise ComparisonInputError("at least two responses are required")

    models: set[str] = set()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    topics: dict[str, str] = {}

    for response_index, response in enumerate(responses):
        if not isinstance(response, dict):
            raise ComparisonInputError(f"responses[{response_index}] must be an object")
        model = _clean(response.get("model"), f"responses[{response_index}].model")
        if model in models:
            raise ComparisonInputError(f"duplicate model name: {model}")
        models.add(model)
        claims = response.get("claims")
        if not isinstance(claims, list):
            raise ComparisonInputError(f"responses[{response_index}].claims must be a list")

        for claim_index, claim in enumerate(claims):
            prefix = f"responses[{response_index}].claims[{claim_index}]"
            if not isinstance(claim, dict):
                raise ComparisonInputError(f"{prefix} must be an object")
            topic = _clean(claim.get("topic"), f"{prefix}.topic")
            stance = _clean(claim.get("stance"), f"{prefix}.stance").casefold()
            if stance not in VALID_STANCES:
                raise ComparisonInputError(f"{prefix}.stance must be one of {sorted(VALID_STANCES)}")
            evidence = claim.get("evidence", "")
            if not isinstance(evidence, str):
                raise ComparisonInputError(f"{prefix}.evidence must be a string")
            key = _topic_key(topic)
            topics.setdefault(key, topic)
            grouped[key].append({
                "model": model,
                "topic": topic,
                "stance": stance,
                "evidence": evidence.strip(),
                "evidence_provided": bool(evidence.strip()),
                "source": claim.get("source"),
            })

    comparisons = []
    for key in sorted(grouped):
        claims = grouped[key]
        stances = sorted({claim["stance"] for claim in claims})
        substantive = {stance for stance in stances if stance in {"supports", "opposes"}}
        if len(substantive) > 1:
            status = "direct_disagreement"
        elif len(stances) > 1:
            status = "stance_difference"
        else:
            status = "aligned"
        comparisons.append({
            "topic": topics[key],
            "status": status,
            "stances": stances,
            "claims": claims,
            "evidence_complete": all(claim["evidence_provided"] for claim in claims),
        })

    return {
        "schema_version": "1.0",
        "comparator_version": VERSION,
        "models_compared": sorted(models),
        "summary": {
            "responses": len(responses),
            "topics_compared": len(comparisons),
            "direct_disagreements": sum(item["status"] == "direct_disagreement" for item in comparisons),
            "stance_differences": sum(item["status"] == "stance_difference" for item in comparisons),
            "aligned_topics": sum(item["status"] == "aligned" for item in comparisons),
        },
        "limitations": [
            "Only explicitly structured claims are compared.",
            "Topic matching is normalized text matching, not semantic understanding.",
            "A disagreement does not establish which response is correct.",
            "Evidence is recorded, not independently verified.",
            "No models are contacted and no external services are used.",
        ],
        "comparisons": comparisons,
    }
