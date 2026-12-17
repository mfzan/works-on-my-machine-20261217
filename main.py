#!/usr/bin/env python3
"""Entry for make.fun: why the README only says 'works on my machine'."""

import os

ENTRY = (
    "Because that is the only honest line in the repo: my machine has the "
    "secret .env, the uncommitted patch, and a cache from March, so "
    "everywhere else is just a rumour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
