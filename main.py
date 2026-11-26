#!/usr/bin/env python3
"""Funniest Autocorrect Fail — make.fun entry (u-zeroxfive-funniest-autocorrect-fail-ddf82154).

Writes a single-line autocorrect fail to /output/entry.txt with no trailing
newline. The gate requires UTF-8 text of 1-199 characters, not only
whitespace, on one line; the in-code assertions below enforce exactly that.
"""

import os

ENTRY = (
    "I texted Grandma 'I love you' \u2014 autocorrect sent 'I loathe you.' "
    "She replied 'noted.' I'm out of the will."
)


def main() -> None:
    # Gate assertions, mirroring the kit: 1-199 chars, single line,
    # not only whitespace, no trailing newline.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert not ENTRY.endswith("\n"), "no trailing newline allowed"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
