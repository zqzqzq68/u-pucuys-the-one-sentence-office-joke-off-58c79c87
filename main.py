#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original one-sentence joke about office life to the harness
output file. Standard library only, no input, no network and no randomness,
so two runs produce byte-identical output.
"""

import os
import sys

JOKE = "My manager calls the team a family, which is touching until you realise the only inheritance is his unfinished work."

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 199


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, OUTPUT_FILENAME)


def main():
    joke = JOKE.strip()
    if not 1 <= len(joke) <= MAX_CHARS:
        raise SystemExit(
            "joke must be 1-%d characters, got %d" % (MAX_CHARS, len(joke))
        )
    if "\n" in joke or not joke.endswith("."):
        raise SystemExit("joke must be one line ending in a full stop")
    if sum(joke.count(mark) for mark in ".!?") != 1:
        raise SystemExit("joke must hold exactly one sentence")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(joke)
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
