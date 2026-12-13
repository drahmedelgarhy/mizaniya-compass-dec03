"""Programmatic Portal & Government F5 WAF Validator for impacthackathon.itida.gov.eg.

Replicates the exact client-side and WAF regex checks from index-BsP9LTSC.js:
  - lr rules (HTML tags, JS patterns, SQL injection phrases, OS paths, template syntax)
  - pr firewall traits (disallowed quotes, ampersand, semicolon, < >, %, +, backslash, braces, URLs inside prose fields, emojis, control chars)
  - Exact min/max character limits per form field.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

WAF_RULES = [
    ("html", re.compile(r"<\s*/?\s*[a-z!?][^>]*>", re.I), "HTML tags"),
    ("script", re.compile(r"javascript\s*:|\bon[a-z]{3,}\s*=|\beval\s*\(|document\.(cookie|write)", re.I), "JS code"),
    ("sql", re.compile(r"['\"]\s*(or|and)\s+['\"\w]+\s*=\s*['\"\w]+|\bunion\b[\s\S]{0,20}\bselect\b|;\s*(drop|delete|truncate|alter|insert|update|exec)\b|/\*[\s\S]*?\*/", re.I), "SQL-like terms"),
    ("path", re.compile(r"\.\.[/\\]|/etc/(passwd|shadow)|\bcmd\.exe\b|\bpowershell(\.exe)?\s+-", re.I), "OS paths"),
    ("template", re.compile(r"\$\{[^}]*\}|\{\{[^}]*\}\}"), "Template syntax"),
]

PROSE_BANNED_TRAITS = [
    ("apostrophe", re.compile(r"'")),
    ("quote", re.compile(r'"')),
    ("ampersand", re.compile(r"&")),
    ("semicolon", re.compile(r";")),
    ("lt-gt", re.compile(r"[<>]")),
    ("percent", re.compile(r"%")),
    ("plus", re.compile(r"\+")),
    ("backslash", re.compile(r"\\")),
    ("braces", re.compile(r"[{}]")),
    ("url_in_prose", re.compile(r"https?://", re.I)),
    ("double_dot", re.compile(r"\.\.")),
    ("control", re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")),
    ("emoji", re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")),
]

LIMITS = {
    "title": (5, 200),
    "proposedSolution": (50, 1000),
    "technologyApproach": (30, 1000),
    "addedValue": (30, 1000),
    "executiveSummary": (50, 1000),
    "technicalSupportDetails": (10, 2000),
    "supportingLinks": (0, 1000),
}


def validate_submission_fields(fields: dict[str, str]) -> tuple[bool, list[str]]:
    errors: list[str] = []
    for key, (min_len, max_len) in LIMITS.items():
        val = (fields.get(key) or "").strip()
        length = len(val)
        if length < min_len or length > max_len:
            errors.append(f"[{key}] Length {length} outside [{min_len}, {max_len}]")

        for rname, pat, desc in WAF_RULES:
            if pat.search(val):
                errors.append(f"[{key}] Triggered portal rule '{rname}' ({desc})")

        if key != "supportingLinks":
            for tname, tpat in PROSE_BANNED_TRAITS:
                if tpat.search(val):
                    errors.append(f"[{key}] Contains WAF-sensitive trait '{tname}'")
    return (len(errors) == 0, errors)


if __name__ == "__main__":
    payload_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "submission_fields.json"
    data = json.loads(payload_path.read_text(encoding="utf-8"))
    ok, errs = validate_submission_fields(data)
    for k in LIMITS:
        v = (data.get(k) or "").strip()
        mn, mx = LIMITS[k]
        print(f" - {k:24s}: {len(v):4d} / {mx} chars (min {mn})")
    if not ok:
        print("\nVALIDATION FAILED:")
        for e in errs:
            print("  *", e)
        sys.exit(1)
    print("\nALL FIELDS PASSED 100% PORTAL & WAF VALIDATION")
