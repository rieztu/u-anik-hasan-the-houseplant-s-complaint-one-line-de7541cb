"""Seven days dry: the houseplant files its one-line complaint."""

import os

ENTRY = "Day seven without water and I'm photosynthesizing pure resentment. Water me now, or rehearse explaining the corpse to your guests."
LIMIT_CHARS = 140
LIMIT_WORDS = 20


def check_line(line):
    assert isinstance(line, str)
    assert line == line.strip()
    assert "\n" not in line
    assert len(line) <= LIMIT_CHARS
    assert len(line.split()) <= LIMIT_WORDS


# Write the complaint exactly as written: a single line, no trailing newline.
def main():
    check_line(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
