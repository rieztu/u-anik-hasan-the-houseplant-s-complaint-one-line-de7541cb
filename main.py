"""One-line entry for u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb (make.fun program/v1).

The houseplant's complaint, one line: a text message from a thirsty
houseplant to its owner after a week without water.
Writes the entry line to /output/entry.txt and prints it.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = "Day seven without water and I'm photosynthesizing pure resentment. Water me now, or rehearse explaining the corpse to your guests."

# Gate for this bounty: the line must fit in 140 chars and be a single line.
assert len(LINE) <= 140, f"line is {len(LINE)} chars, over the 140-char gate"
assert "\n" not in LINE, "line must be a single line"

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
