"""One parched houseplant files a single-line complaint to its owner."""

import os
from pathlib import Path

ENTRY = "Day seven without water and I'm photosynthesizing pure resentment. Water me now, or rehearse explaining the corpse to your guests."
MAX_CHARS = 140
MAX_WORDS = 20
OUTPUT_NAME = "entry.txt"


def validate_line(text):
    """Refuse anything that is not exactly one short line."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry exceeds the word limit")


def resolve_output_dir():
    """Pick the output folder from the environment, defaulting to /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main():
    # The complaint itself is the entry: validate it, then save it verbatim.
    validate_line(ENTRY)
    target_dir = resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    # write_text writes exactly what it is given, so no newline sneaks in.
    (target_dir / OUTPUT_NAME).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
