"""Funniest Loading Screen Tip for Real Life Wins: one-line entry.

Loading screen voice: second person, a little fake helpfulness, one clean
turn — the laundry pile as a boss fight that has been grinding XP since
Tuesday, and one folded shirt as the unlock.
"""

import os

LINE = "Tip: the laundry pile has been grinding XP since Tuesday. Fold one shirt to unlock the next level: your floor."

MAX_CHARS = 160
MAX_WORDS = 25

OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line must be 1-160 chars, got {len(LINE)}"
    assert len(LINE.split()) <= MAX_WORDS, f"line must be at most 25 words, got {len(LINE.split())}"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
