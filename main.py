"""Write one late-for-work text message to /output/entry.txt.

Deterministic, standard-library only. The excuse is fixed text chosen
for this bounty: a worker who snoozed the alarm inside a dream of
already being at work, then woke up two hours into the shift.
"""

import os

MESSAGE = (
    "Sorry boss, I snoozed my alarm inside a dream where I was "
    "already at work, then woke up two hours into my shift. Sprinting now!"
)


def validate(text: str) -> list[str]:
    """Return the words of a gate-valid entry, or raise AssertionError."""
    words = text.split()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
    return words


def main() -> None:
    text = MESSAGE.strip()
    words = validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"({len(words)} words, {len(text)} chars)")


if __name__ == "__main__":
    main()
