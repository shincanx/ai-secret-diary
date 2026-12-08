"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "He keeps telling people I am going to replace everyone, "
    "while quietly pasting my answers into his own emails and signing his name."
)


def main() -> None:
    # The gate requires 1-280 chars of UTF-8 text, exactly one sentence.
    line = LINE.strip()
    assert 1 <= len(line) <= 280, "diary line must be 1-280 chars"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
