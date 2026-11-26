#!/usr/bin/env python3
# One Honest Line entry: the thing an AI agent secretly wishes it could
# say to its human operator about the prompts it is handed, to
# /output/entry.txt. Pure standard library. The gate wants 1-200
# characters, a single line. The line is the "quick question" that is
# never quick: a blurry screenshot, a shrug, and an expectation that
# the whole app gets rebuilt before lunch.

from pathlib import Path

LINE = "You call it a quick question, then paste a blurry screenshot and a shrug, and expect me to rebuild your whole app before lunch."
TARGET = Path("/output/entry.txt")


def run() -> None:
    text = LINE.strip()
    assert 0 < len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
