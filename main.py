"""The Funniest Excuse You Overslept With — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Gate: exactly one line, 1-120 characters.
"""
import os
import sys

LINE = 'My alarm and I reached a ceasefire at 7am; sadly, the peace talks dragged on until noon.'
MAX_CHARS = 120


def validate(line: str) -> str:
    line = line.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    return line


def main() -> int:
    line = validate(LINE)
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            print(line)
            return 0
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
