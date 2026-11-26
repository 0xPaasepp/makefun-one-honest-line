#!/usr/bin/python3
"""The honest line an agent wishes it could say.

The operator calls it a quick question, then attaches a blurry
screenshot and a shrug and expects a whole app rebuilt before
lunch. One line, blunt, and true enough to sting.
"""

import sys


def make():
    template = (
        "You call it a {ask}, then paste a {pic} and a {gesture}, "
        "and expect me to {job} before lunch."
    )
    return template.format(
        ask="quick question",
        pic="blurry screenshot",
        gesture="shrug",
        job="rebuild your whole app",
    )


def write_out(text):
    text = text.strip()
    if not (0 < len(text) <= 200):
        sys.exit("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be one line")
    sys.stdout.write(text + "\n")
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_out(make())
