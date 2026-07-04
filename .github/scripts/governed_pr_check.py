#!/usr/bin/env python3
"""Report-only validator for HUMMBL governed pull request metadata."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


BOUNDARY_OPTIONS = (
    "Public",
    "Private",
    "Internal-only",
    "Sensitive / requires review",
)
SOURCE_STATUS_OPTIONS = (
    "No source/canon impact",
    "Source candidate only",
    "Prior art",
    "Canon-bearing change",
    "Deprecated/removal",
)
CHANGE_CLASS_OPTIONS = (
    "Docs-only",
    "CI/CD",
    "Source packet",
    "Code/runtime",
    "Governance",
    "Public surface",
)

CANON_TERMS = ("canon", "canonical", "verified", "official")
PRIVATE_MARKERS = (
    "private repo",
    "private-only",
    "internal-only",
    "confidential",
    "secret",
)
PLACEHOLDER_PATTERNS = (
    r"^\s*$",
    r"tests/checks run:\s*$",
    r"receipt:\s*$",
    r"todo\b",
    r"tbd\b",
    r"n/a\s*$",
)
GOVERNANCE_SENSITIVE_PREFIXES = (
    ".github/",
    "CODEOWNERS",
    "CONSTITUTION.md",
    "GOVERNANCE.md",
    "KRINEIA.md",
    "hummbl.repo.yaml",
)


@dataclass(frozen=True)
class Finding:
    level: str
    code: str
    message: str


def checked_options(body: str, options: Iterable[str]) -> list[str]:
    selected: list[str] = []
    for option in options:
        pattern = re.compile(
            rf"^\s*-\s*\[[xX]\]\s*{re.escape(option)}\s*$",
            re.MULTILINE,
        )
        if pattern.search(body):
            selected.append(option)
    return selected


def section_text(body: str, heading: str) -> str:
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}\s*$\n(?P<body>.*?)(?=^##\s+|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(body)
    if not match:
        return ""
    return match.group("body").strip()


def has_linked_issue(body: str) -> bool:
    patterns = (
        r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+#\d+\b",
        r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+https://github\.com/[^/\s]+/[^/\s]+/issues/\d+\b",
        r"\blinked issue\s*[:#]\s*\d+\b",
    )
    return any(re.search(pattern, body, re.IGNORECASE) for pattern in patterns)


def is_placeholder(text: str) -> bool:
    normalized = text.strip().lower()
    if not normalized:
        return True
    return any(re.search(pattern, normalized, re.IGNORECASE) for pattern in PLACEHOLDER_PATTERNS)


def body_without_unchecked_options(body: str) -> str:
    lines = []
    for line in body.splitlines():
        if re.match(r"^\s*-\s*\[\s*\]\s+", line):
            continue
        lines.append(line)
    return "\n".join(lines)


def changed_files_from_json(path: Path | None) -> list[str]:
    if path is None:
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        files = payload
    elif isinstance(payload, dict):
        files = payload.get("files", [])
    else:
        return []
    result: list[str] = []
    for item in files:
        if isinstance(item, dict) and isinstance(item.get("filename"), str):
            filename = item["filename"]
            result.append(filename)
    return result


def governance_sensitive_files(files: Iterable[str]) -> list[str]:
    sensitive: list[str] = []
    for filename in files:
        if filename in GOVERNANCE_SENSITIVE_PREFIXES:
            sensitive.append(filename)
            continue
        if any(filename.startswith(prefix) for prefix in GOVERNANCE_SENSITIVE_PREFIXES):
            sensitive.append(filename)
    return sensitive


def validate(body: str, changed_files: Iterable[str]) -> list[Finding]:
    findings: list[Finding] = []

    if not has_linked_issue(body):
        findings.append(Finding("warning", "linked-issue-missing", "No linked issue closure/reference was found."))

    for code, label, options in (
        ("boundary", "boundary", BOUNDARY_OPTIONS),
        ("source-status", "source status", SOURCE_STATUS_OPTIONS),
        ("change-class", "change class", CHANGE_CLASS_OPTIONS),
    ):
        selected = checked_options(body, options)
        if not selected:
            findings.append(Finding("warning", f"{code}-missing", f"No {label} option is selected."))
        elif len(selected) > 1:
            joined = ", ".join(selected)
            findings.append(Finding("warning", f"{code}-multiple", f"Multiple {label} options are selected: {joined}."))

    evidence = section_text(body, "Evidence")
    if is_placeholder(evidence):
        findings.append(Finding("warning", "evidence-placeholder", "Evidence is blank or placeholder-only."))

    lower_body = body.lower()
    lower_asserted_body = body_without_unchecked_options(body).lower()
    has_gate_marker = "canon-bearing change" in lower_body or "governance gate" in lower_body
    if any(re.search(rf"\b{re.escape(term)}\b", lower_body) for term in CANON_TERMS) and not has_gate_marker:
        findings.append(Finding("warning", "canon-claim-without-gate", "Canon/official claim appears without a gate marker."))

    boundary = checked_options(body, BOUNDARY_OPTIONS)
    if boundary == ["Public"] and any(marker in lower_asserted_body for marker in PRIVATE_MARKERS):
        findings.append(Finding("warning", "public-boundary-private-marker", "Public-boundary PR includes private/internal markers."))

    classes = checked_options(body, CHANGE_CLASS_OPTIONS)
    if "Code/runtime" in classes:
        if "docs-only" in lower_body or "no runtime change" in lower_body:
            pass
        elif is_placeholder(evidence) or not re.search(r"\b(test|pytest|lint|ci|check)\b", evidence, re.IGNORECASE):
            findings.append(Finding("warning", "runtime-without-test-evidence", "Code/runtime change lacks test evidence or no-runtime declaration."))

    sensitive = governance_sensitive_files(changed_files)
    if sensitive and "owner review" not in lower_body and "codeowners" not in lower_body:
        preview = ", ".join(sensitive[:5])
        if len(sensitive) > 5:
            preview += ", ..."
        findings.append(Finding("warning", "governance-files-without-owner-path", f"Governance-sensitive files changed without owner review path: {preview}."))

    return findings


def format_markdown(findings: list[Finding]) -> str:
    if not findings:
        return "### Governed PR Check\n\nNo report-only findings."
    lines = ["### Governed PR Check", "", "Report-only findings:"]
    for finding in findings:
        lines.append(f"- `{finding.code}`: {finding.message}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--body-file", required=True, type=Path)
    parser.add_argument("--files-json", type=Path)
    parser.add_argument("--markdown-output", type=Path)
    parser.add_argument("--fail-on-findings", action="store_true")
    args = parser.parse_args()

    body = args.body_file.read_text(encoding="utf-8")
    changed_files = changed_files_from_json(args.files_json)
    findings = validate(body, changed_files)
    markdown = format_markdown(findings)

    if args.markdown_output:
        args.markdown_output.write_text(markdown + "\n", encoding="utf-8")
    print(markdown)

    if findings and args.fail_on_findings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
