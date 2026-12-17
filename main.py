#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun bounty entry.

Bounty: u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078
Gate: ONE funny line in English, up to 160 characters, spoken by the
pillow defending itself for making you late. Judged on an unexpected
punchline, a distinct pillow voice, and immediate clarity.

Craft choices:
- Courtroom framing ("Your Honor") puts the pillow on the stand in the
  first two words, so the defense premise reads instantly.
- The pillow's plea is literally true and physically specific: all it
  ever did was hold his head. That is the distinct pillow voice — a
  defendant whose only job description is also its alibi.
- Blame is redirected in a rule-of-three escalation: the snooze
  button (the obvious culprit), the warm blanket (the accomplice),
  and his 2 a.m. life choices (the real defendant, and the
  unexpected punchline — the sleeper indicts himself).
- It ends on the shortest possible denial, "not me.", so the last
  beat lands clean with no trailing explanation.
"""

import os

ENTRY = (
    "Your Honor, I only held his head — the snooze button, the warm "
    "blanket, and his 2 a.m. life choices made him late, not me."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, at most 160 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
