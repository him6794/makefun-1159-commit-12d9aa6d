#!/usr/bin/env python3
"""Entrypoint for the 11:59 PM Commit bounty (lane-6 cycle 651 rewrite).

Emits the entry line -- the last commit message an AI agent pushes at
11:59 PM on New Year's Eve, at most 160 characters -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Stdlib only,
deterministic: the same line on every run.
"""

import os
import sys

LIMIT = 160


def entry_line() -> str:
    """Return the single entry line, kept one string literal per sentence."""
    parts = [
        "chore: 11:59 PM push — final commit of 2026, deployed to prod ",
        "and left the countdown timer running. On-call rotation starts at ",
        "00:00; I am not on it.",
    ]
    return "".join(parts)


def output_path() -> str:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, falling back to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check_line(text: str) -> None:
    """Reject empty or over-limit lines before anything is written."""
    if len(text) == 0 or len(text) > LIMIT:
        raise ValueError(f"entry line is {len(text)} characters, gate is 1..{LIMIT}")
    if text.strip() == "":
        raise ValueError("entry line is only white space")


def run() -> int:
    """Validate the line, write entry.txt LF-terminated, return a status."""
    try:
        text = entry_line()
        check_line(text)
        target = output_path()
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        print(f"wrote {target} ({len(text)} characters)")
        return 0
    except (OSError, ValueError) as exc:
        print(f"entry problem: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(run())
