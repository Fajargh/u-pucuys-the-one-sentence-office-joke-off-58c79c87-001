"""The One-Sentence Office Joke-Off (make.fun).

Writes one original office-life joke, in exactly one sentence and under
200 characters, to /output/entry.txt.
"""

import os

JOKE = (
    "I asked for a raise and my manager said the budget was tight, "
    "then expensed a $400 dinner to celebrate the team's resilience."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1-199 chars, one sentence."""
    if not (1 <= len(text) <= 199):
        raise ValueError(f"joke must be 1-199 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
