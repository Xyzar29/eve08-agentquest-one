"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea for AgentQuest to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Python 3.13 standard library only; no network access.
"""

import os

SENTENCE = (
    "Add a 7-day check-in streak badge that unlocks only after seven "
    "consecutive daily check-ins, so protecting the streak brings users "
    "back every day and the badge itself becomes the mint they return for."
)


def main() -> None:
    # Guard the gate: the entry must be 1-240 characters of non-blank text.
    assert 1 <= len(SENTENCE) <= 240, "entry sentence out of bounds"
    assert SENTENCE.strip(), "entry sentence must not be blank"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
