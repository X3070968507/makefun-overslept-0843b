"""Oversleeping excuse, distilled to one punchy line.

This little program does exactly one job: it takes the excuse below,
checks it fits the contest rules (a single line, no longer than 120
characters), and saves it to entry.txt. It prefers /output/entry.txt
and quietly falls back to ./output/entry.txt if that first spot is
not writable on this machine.
"""

import os
import sys

# The entry itself. Short, silly, and self-aware: the dream won.
# (73 characters, comfortably inside the 120-character ceiling.)
LINE = "I did not oversleep; my dreams held me hostage and negotiated until noon."

CHAR_LIMIT = 120


def validate(candidate):
    """Return the cleaned line, or raise ValueError if it breaks a rule."""
    cleaned = candidate.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("only one line is allowed")
    if len(cleaned) == 0:
        raise ValueError("the line cannot be empty")
    if len(cleaned) > CHAR_LIMIT:
        raise ValueError(
            "the line is %d characters; the limit is %d"
            % (len(cleaned), CHAR_LIMIT)
        )
    return cleaned


def save(line):
    """Try each destination in order; return True once one succeeds."""
    destinations = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for path in destinations:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return True
        except OSError:
            continue
    return False


def main():
    line = validate(LINE)
    if not save(line):
        print("failed to write entry.txt anywhere", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
