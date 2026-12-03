#!/usr/bin/env python3
"""Validate the GLOBAL AI WORLD AI Tools & Agents source intake and catalogue."""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
INTAKE = DATA / "source-intake"

EXPECTED_BATCH_COUNTS = [69, 69, 69, 69, 65]
EXPECTED_ASSESSMENT_COUNTS = {
    "High potential — demonstrated workflow; verify independently": 70,
    "Medium — potentially useful; needs hands-on test": 214,
    "Low/Medium — promotional claim; verify before use": 47,
    "Exclude / risk": 10,
}
TOOL_TYPES = {
    "AI tool", "AI agent platform", "agent framework", "model/API",
    "automation platform", "developer tool", "other",
}
PRICING_MODELS = {
    "free", "freemium", "paid subscription", "usage-based",
    "open-source self-hosted", "contact sales", "mixed", "unknown",
}
API_STATES = {"yes", "no", "limited", "unknown"}
NEPAL_STATES = {
    "verified available", "verified restricted",
    "verified unavailable", "unknown",
}
VERIFICATION_STATES = {
    "candidate", "pending", "partially verified", "verified",
    "discontinued", "not a usable product", "duplicate",
}
INTEGRATION_TYPES = {
    "native", "API", "webhook", "MCP", "SDK", "community", "unknown",
}
ARRAY_FIELDS = (
    "integrations", "integration_types", "platforms",
    "setup_steps", "limitations", "evidence_urls",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(path)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def valid_http_url(value: str) -> bool:
    if not value:
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def main() -> int:
    errors: list[str] = []
    source_rows: list[dict[str, str]] = []
    for index, expected in enumerate(EXPECTED_BATCH_COUNTS, start=1):
        path = INTAKE / f"source-queue-{index:03d}.csv"
        try:
            rows = read_csv(path)
            source_rows.extend(rows)
            if len(rows) != expected:
                errors.append(f"{path.name}: expected {expected} rows, found {len(rows)}")
        except Exception as exc:
            errors.append(f"{path.name}: {exc}")

    source_ids = [row.get("source_id", "") for row in source_rows]
    source_urls = [row.get("original_url", "") for row in source_rows]
    if len(source_rows) != 341:
        errors.append(f"source intake: expected 341 rows, found {len(source_rows)}")
    if len(set(source_ids)) != len(source_ids):
        errors.append("source intake contains duplicate source_id values")
    if len(set(source_urls)) != len(source_urls):
        errors.append("source intake contains duplicate original_url values")
    if any(not valid_http_url(url) for url in source_urls):
        errors.append("source intake contains a missing or invalid original_url")
    if any(row.get("source_status") != "STILL_USEFUL_IMPORTED" for row in source_rows):
        errors.append("source intake contains an unexpected source_status")
    if any(row.get("verification_status") != "NOT_VERIFIED" for row in source_rows):
        errors.append("source intake must not silently promote imported leads to verified")

    assessment_rows: list[dict[str, str]] = []
    for name, expected in (
        ("source-assessments-001.csv", 171),
        ("source-assessments-002.csv", 170),
    ):
        try:
            rows = read_csv(INTAKE / name)
            assessment_rows.extend(rows)
            if len(rows) != expected:
                errors.append(f"{name}: expected {expected} rows, found {len(rows)}")
        except Exception as exc:
            errors.append(f"{name}: {exc}")

    assessment_ids = [row.get("source_id", "") for row in assessment_rows]
    if len(assessment_rows) != 341:
        errors.append(f"assessment map: expected 341 rows, found {len(assessment_rows)}")
    if set(assessment_ids) != set(source_ids):
        errors.append("assessment map source IDs do not exactly match source intake IDs")
    assessment_counts = Counter(row.get("initial_assessment", "") for row in assessment_rows)
    if dict(assessment_counts) != EXPECTED_ASSESSMENT_COUNTS:
        errors.append(
            "assessment distribution mismatch: "
            + json.dumps(dict(assessment_counts), ensure_ascii=False, sort_keys=True)
        )

    try:
        tools = read_csv(DATA / "tools.csv")
        if len(tools) != 6:
            errors.append(f"tools.csv: expected 6 preliminary records, found {len(tools)}")
        required = {
            "record_id", "name", "canonical_name", "category",
            "tool_type", "official_url", "documentation_url",
            "verification_status",
        }
        for row in tools:
            missing = [key for key in required if not row.get(key)]
            if missing:
                errors.append(f"{row.get('record_id', 'unknown')}: missing {missing}")
            if row.get("tool_type") not in TOOL_TYPES:
                errors.append(f"{row.get('record_id')}: invalid tool_type")
            if row.get("pricing_model") not in PRICING_MODELS:
                errors.append(f"{row.get('record_id')}: invalid pricing_model")
            if row.get("api_available") not in API_STATES:
                errors.append(f"{row.get('record_id')}: invalid api_available")
            if row.get("nepal_availability") not in NEPAL_STATES:
                errors.append(f"{row.get('record_id')}: invalid nepal_availability")
            if row.get("verification_status") not in VERIFICATION_STATES:
                errors.append(f"{row.get('record_id')}: invalid verification_status")
            if row.get("verification_status") == "verified":
                errors.append(
                    f"{row.get('record_id')}: preliminary catalogue record cannot be auto-promoted"
                )
            for key in ("official_url", "documentation_url"):
                if not valid_http_url(row.get(key, "")):
                    errors.append(f"{row.get('record_id')}: invalid {key}")
            for key in ARRAY_FIELDS:
                try:
                    value = json.loads(row.get(key) or "[]")
                    if not isinstance(value, list):
                        raise ValueError("expected JSON array")
                    if key == "integration_types" and any(
                        item not in INTEGRATION_TYPES for item in value
                    ):
                        errors.append(f"{row.get('record_id')}: invalid integration_types value")
                    if key == "evidence_urls" and any(
                        not valid_http_url(item) for item in value
                    ):
                        errors.append(f"{row.get('record_id')}: invalid evidence URL")
                except Exception as exc:
                    errors.append(f"{row.get('record_id')}: invalid {key}: {exc}")
    except Exception as exc:
        errors.append(f"tools.csv: {exc}")

    summary = {
        "source_records": len(source_rows),
        "unique_source_ids": len(set(source_ids)),
        "unique_source_urls": len(set(source_urls)),
        "assessment_records": len(assessment_rows),
        "tool_records": 6,
        "assessment_distribution": dict(assessment_counts),
        "errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
