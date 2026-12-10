#!/usr/bin/env python3
"""Writes one funny real-life error message to /output/entry.txt.

The message is a single sentence about an everyday human problem,
with a realistic, deadpan error code. Standard library only,
deterministic, no network access.
"""

import os

MESSAGE = (
    "ERROR ERR_SOCK_404: One sock could not be located because "
    "the dryer has declined to comment."
)

MAX_CHARS = 180
MAX_WORDS = 25


def main() -> None:
    message = MESSAGE.strip()
    if not 1 <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"message must be 1-{MAX_CHARS} characters, got {len(message)}"
        )
    words = message.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"message must be at most {MAX_WORDS} words, got {len(words)}"
        )
    # One sentence only: exactly one sentence-ending period.
    if message.count(".") != 1:
        raise ValueError("message must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)


if __name__ == "__main__":
    main()
