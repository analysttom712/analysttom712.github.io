"""Fail if a pull request body skips the claim-to-proof table or a standing check.

The body comes from .github/pull_request_template.md. Rules:
  - The claim-to-proof table (Claim | Page | Proof) must be present.
  - It needs at least one filled row (claim, page and proof all non-empty and
    not the <placeholder>), unless "No claims added" is ticked. Ticking it with
    filled rows is a contradiction and also fails.
  - The three standing checks must be present and ticked, and no other box
    may be left unticked ("No claims added" is the one exception).
HTML comments are ignored, so template guidance never counts as content.

Usage:
  CI:    PR_BODY="$body" python -I scripts/check_pr_body.py
  Local: python -I scripts/check_pr_body.py path/to/body.md
Exit codes: 0 = pass, 1 = fail.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

# Lowercase phrase that identifies each required box.
STANDING_CHECKS = {
    "description": "front-matter `description` re-read",
    "unslop": "unslop pass",
    "_site/": "`_site/` checked for unexpected pages",
}
NO_CLAIMS = "no claims added"

BOX = re.compile(r"^\s*[-*]\s+\[( |x|X)\]\s+(.*)$")
PLACEHOLDER = re.compile(r"^<[^>]*>$")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def find_table(lines: list[str]) -> list[list[str]] | None:
    """Return the data rows of the Claim | Page | Proof table, or None if absent."""
    for i, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        head = [c.lower() for c in cells(line)]
        if len(head) >= 3 and head[0].startswith("claim") and head[1].startswith("page") \
                and head[2].startswith("proof"):
            rows = []
            for row in lines[i + 1:]:
                if not row.lstrip().startswith("|"):
                    break
                parts = cells(row)
                if all(re.fullmatch(r":?-+:?", c) for c in parts if c):
                    continue  # separator row
                rows.append(parts)
            return rows
    return None


def filled(row: list[str]) -> bool:
    return len(row) >= 3 and all(c and not PLACEHOLDER.match(c) for c in row[:3])


def check(body: str) -> list[str]:
    body = re.sub(r"<!--.*?-->", "", body.replace("\r\n", "\n"), flags=re.S)
    lines = body.split("\n")
    errors: list[str] = []

    boxes = [(m.group(1) != " ", m.group(2).strip()) for m in map(BOX.match, lines) if m]
    no_claims = any(t and NO_CLAIMS in text.lower() for t, text in boxes)

    rows = find_table(lines)
    if rows is None:
        errors.append("Claim-to-proof table is missing (header: | Claim | Page | Proof |).")
    else:
        real = [r for r in rows if filled(r)]
        partial = [r for r in rows if not filled(r) and any(c and not PLACEHOLDER.match(c) for c in r)]
        for r in partial:
            errors.append(f"Table row is incomplete (claim, page and proof all needed): | {' | '.join(r)} |")
        if not real and not no_claims:
            errors.append('Table has no claim rows. Fill it in, or tick "No claims added".')
        if real and no_claims:
            errors.append('"No claims added" is ticked but the table has claim rows. Untick one.')

    for key, label in STANDING_CHECKS.items():
        match = [t for t, text in boxes if key in text.lower()]
        if not match:
            errors.append(f"Standing check is missing: {label}.")
        elif not all(match):
            errors.append(f"Standing check is not ticked: {label}.")

    for ticked, text in boxes:
        lower = text.lower()
        if ticked or NO_CLAIMS in lower or any(k in lower for k in STANDING_CHECKS):
            continue
        errors.append(f"Unticked box: {text}")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) > 1:
        body = Path(argv[1]).read_text(encoding="utf-8")
    else:
        body = os.environ.get("PR_BODY", "")
    errors = check(body)
    if errors:
        for e in errors:
            print(f"::error::{e}")
        print(f"check_pr_body: FAIL ({len(errors)} problem(s)). Edit the PR body; the check re-runs on edit.")
        return 1
    print("check_pr_body: PASS (claim-to-proof table and standing checks complete).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
