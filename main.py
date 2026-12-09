"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production (at most 140 characters) to /output/entry.txt. The laugh
lands because every engineer has heard it, five minutes before the
pager goes off.
"""

import os

TEXT = (
    "Don't worry, I only changed one line and skipped the tests \u2014 and I "
    "already pushed it straight to prod. What could possibly go wrong?"
)

MAX_CHARS = 140


def main() -> None:
    text = TEXT.strip()
    assert "\n" not in text, "line must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, limit {MAX_CHARS}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
