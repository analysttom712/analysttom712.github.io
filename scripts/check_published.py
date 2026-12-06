"""Fail if the rendered site publishes a top-level path that is not on the allowlist,
or if an allowlisted path is missing.

The allowlist is scripts/published_paths.txt: one top-level entry of _site/ per
line, folders ending in "/", "#" for comments. A new page therefore needs a
one-line allowlist change in the same PR, which makes it visible in review.
Alias redirects (cat/, dealer-pack/, benefits-recon/) are on the list on purpose:
losing one breaks an old link.

Usage (after `quarto render`):  python -I scripts/check_published.py [_site] [allowlist]
Exit codes: 0 = clean, 1 = unexpected or missing paths, 2 = no site to check.
"""

from __future__ import annotations

import sys
from pathlib import Path

DEFAULT_ALLOWLIST = Path(__file__).with_name("published_paths.txt")


def load(path: Path) -> set[str]:
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.add(line)
    return out


def main(argv: list[str]) -> int:
    site = Path(argv[1] if len(argv) > 1 else "_site")
    allow_file = Path(argv[2]) if len(argv) > 2 else DEFAULT_ALLOWLIST
    if not site.is_dir():
        print(f"check_published: {site} not found. Run `quarto render` first.")
        return 2
    allowed = load(allow_file)
    actual = {p.name + ("/" if p.is_dir() else "") for p in site.iterdir()}

    unexpected = sorted(actual - allowed)
    missing = sorted(allowed - actual)
    for p in unexpected:
        print(f"::error::Unexpected published path: _site/{p} (add it to {allow_file.as_posix()} if intended)")
    for p in missing:
        print(f"::error::Allowlisted path not published: _site/{p}")
    if unexpected or missing:
        print(f"check_published: FAIL ({len(unexpected)} unexpected, {len(missing)} missing)")
        return 1
    print(f"check_published: PASS ({len(actual)} top-level paths match the allowlist)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
