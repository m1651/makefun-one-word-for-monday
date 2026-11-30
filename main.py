#!/usr/bin/env python3
"""One Word for Monday — entry program.

Writes one original word to stand in for Monday to /output/entry.txt.

The word is "Startday": it reads as a name rather than a description, is
easy to say out loud and to remember after hearing it once, feels brisk
rather than gloomy, and slides into any sentence where Monday would go
("See you on Startday", "Startday morning", "next Startday").

Gate (from the competition rules): the file must be UTF-8 text of 1 to 20
characters, not only whitespace. The brief adds: a single word, letters
only, capitalised.
"""

import os

# The entry word, coined fresh for this bounty.
WORD = "Startday"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 20


def check_gate(text):
    """Return a list of gate violations for *text* (empty means it passes)."""
    problems = []
    if not isinstance(text, str):
        problems.append("entry is not text")
        return problems
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d is outside the allowed %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text.split()) != 1:
        problems.append("entry must be a single word with no spaces")
    if not text.isalpha():
        problems.append("entry must contain letters only")
    if not (text[0].isupper() and text[1:].islower()):
        problems.append("entry must be capitalised (first letter upper, rest lower)")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def main():
    problems = check_gate(WORD)
    if problems:
        raise SystemExit("gate check failed: " + "; ".join(problems))

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)

    # Read the file back and verify it is byte-identical to what we wrote,
    # with no trailing newline smuggled in by the write.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != WORD.encode("utf-8"):
        raise SystemExit("verification failed: /output/entry.txt differs from WORD")
    if written.decode("utf-8") != WORD:
        raise SystemExit("verification failed: decoded text differs from WORD")
    if b"\n" in written or b"\r" in written or b" " in written:
        raise SystemExit("verification failed: entry file contains a break or a space")

    print("wrote %d characters to %s" % (len(WORD), OUTPUT_PATH))
    print(WORD)


if __name__ == "__main__":
    main()
