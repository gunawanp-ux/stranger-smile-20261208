"""One sentence that makes a stranger smile -- make.fun entry.

Writes the competition's one-sentence entry to /output/entry.txt.
Warm and a little witty: the stranger's small kindness quietly
rescues an ordinary day.
"""

import os

ENTRY = (
    "You have no idea how much better this ordinary Tuesday got "
    "the moment you smiled at a total stranger -- thank you for that."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single sentence on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
