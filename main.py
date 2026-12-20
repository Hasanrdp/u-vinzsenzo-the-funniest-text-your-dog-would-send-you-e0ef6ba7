#!/usr/bin/env python3
"""The funniest text my dog would send me.

One line, written to /output/entry.txt for the make.fun judge.
The joke: a dog treating a nearly full water bowl as a
life-or-death emergency, complete with a will that pointedly
leaves the cat nothing.
"""

import hashlib
import os

TEXT = (
    "urgent: my water bowl is at 80%, which is basically empty. "
    "i've written my will. u get the tennis ball. the cat gets nothing."
)

# Pinned so an accidental edit to the line fails loudly instead of
# silently shipping a different joke to the judge.
EXPECTED_BYTES = 125
EXPECTED_SHA256 = "2b49f9c1c342ef169266ce2f658dca31b1f582d9508447412a63bf940ba53b8b"


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
