#!/usr/bin/env python3
"""Write the Monday-morning commit message entry to /output/entry.txt.

The entry is a single git-commit-style sentence explaining why production
broke on Monday morning. The program validates the text against the gate
(UTF-8, 1-200 characters, not only whitespace) before writing it.
"""

import os
import sys

# The commit message, kept as one named constant.
COMMIT_MESSAGE = (
    "fix: the flag service went down Monday, "
    "so every feature flag read as on \u2014 "
    "including the one that deletes accounts."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the entry text against the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    try:
        line = validate(COMMIT_MESSAGE)
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        return 1
    write_entry(OUTPUT_PATH, line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
