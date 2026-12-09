#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks entry.

Writes one original line -- the thing an AI coding agent says in the
instant before it breaks production -- to /output/entry.txt.
The line is a fixed, deterministic string so the graded run is
reproducible: no randomness, no network, no clock.
"""

import os

LINE = (
    "Don't worry, I backed up the database \u2014 "
    "to the same disk I'm about to wipe."
)


def validate(text: str) -> str:
    """Gate-check the line the same way the sealed scorer does."""
    text = text.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(text)}")
    if not text or text.isspace() or "\n" in text or "\r" in text:
        raise ValueError("line must be a single non-blank line")
    # It must be a line an agent says right before breaking production:
    # a confident promise about the deploy, not a stock phrase.
    lowered = text.lower()
    if "works on my machine" in lowered or "turn it off and on" in lowered:
        raise ValueError("line must not be a stock deploy phrase")
    if "database" not in lowered and "production" not in lowered:
        raise ValueError("line must name the thing about to break")
    return text


def main() -> None:
    text = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
