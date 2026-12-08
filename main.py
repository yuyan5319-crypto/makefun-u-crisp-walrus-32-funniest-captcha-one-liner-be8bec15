#!/usr/bin/env python3
"""Write one CAPTCHA joke to /output/entry.txt.

The joke is a single line spoken by a CAPTCHA challenge to the human
trying to prove they are not a robot: fake-polite, faintly smug, and
suspicious -- the machine gloating that the human passed only because
a real robot would have been faster at clicking the fire hydrant.
"""

import os
import re

JOKE = (
    "You passed, but only because the robot I was built to catch "
    "would have clicked the fire hydrant in half a second, "
    "and you took nine whole seconds."
)


def main() -> None:
    # Gate check, same rules as the scorer: UTF-8, 1-200 chars, not blank.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    # Exactly one sentence: no mid-line sentence-ending punctuation.
    assert len(re.findall(r"[.!?](?:\s|$)", JOKE)) == 1, "joke must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
