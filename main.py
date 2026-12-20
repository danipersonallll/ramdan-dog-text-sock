#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

Writes one dog text to entry.txt in the output directory.
Four minutes alone and the report already covers the couch,
the mailman, and one sock that was definitely like that.
"""
import os
from pathlib import Path

TEXT = (
    "You left 4 minutes ago. I have guarded the couch, judged "
    "the mailman, and eaten nothing suspicious. The sock was "
    "already chewed like that."
)
MAX_CHARS = 160


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
