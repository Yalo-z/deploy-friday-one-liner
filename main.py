#!/usr/bin/env python3
"""Deploying on a Friday: write one funny line about Friday deploys."""

import os
from pathlib import Path

ENTRY = (
    "I deployed on Friday, and production filed for weekend custody "
    "of my sleep, then paged me to sign the paperwork."
)
LIMIT = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT or "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line within the limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
