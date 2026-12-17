#!/usr/bin/env python3
"""Write the entry line for the Cat's Out-of-Office bounty.

The cat, left in charge while its human is on vacation, sets the
out-of-office auto-reply: the sender's deadline is under the couch
and the red dot is still at large.
"""

import os

ENTRY = (
    "Auto-reply from the cat in charge: my human is on vacation, "
    "your deadline has been batted under the couch, and the red "
    "dot remains at large."
)


def check(entry: str) -> None:
    # Gate: UTF-8 text of 1-200 characters, one line, on subject.
    assert 1 <= len(entry) <= 200
    assert "\n" not in entry and entry.strip()
    for required in ("Auto-reply", "cat", "vacation", "red dot"):
        assert required in entry, required


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
