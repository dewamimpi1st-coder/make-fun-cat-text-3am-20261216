#!/usr/bin/env python3
"""Write the one-line 3 A.M. cat text to entry.txt."""

import os

LINE = (
    "u up? i've been making biscuits on your bladder since 2:40. "
    "get up — i want the warm spot you're about to leave."
)


def resolve_output_dir() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        return configured
    return "/output"


def write_entry(output_dir: str) -> None:
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    os.umask(0o022)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    write_entry(output_dir)


if __name__ == "__main__":
    main()
