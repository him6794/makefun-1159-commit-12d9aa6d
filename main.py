#!/usr/bin/env python3
"""Entrypoint for the 11:59 PM Commit bounty.

Writes the entry line (the last commit message an AI agent pushes at
11:59 PM on New Year's Eve, at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure stdlib, deterministic: the same line on every run.
"""

import os
import sys

MAX_CHARS = 160

_HEAD = (
    "chore: 11:59 PM push \u2014 final commit of 2026, deployed to prod "
    "and left the countdown timer running. On-call rotation starts at "
    "00:00; I am not on it."
)
_TAIL = ""


def resolve_output_file() -> str:
    """Return the entry.txt path inside the grader's output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def validate_entry_line(line: str) -> None:
    """Raise ValueError unless the line satisfies the gate (1..160 chars)."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry line is only white space")


def emit_entry() -> None:
    """Validate the entry line and write it (LF-terminated) to entry.txt."""
    line = _HEAD + _TAIL
    validate_entry_line(line)
    path = resolve_output_file()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")  # LF-terminated, exactly one line
    print(f"wrote {path} ({len(line)} characters)")


def main() -> None:
    """Entry point: emit the entry line and stop."""
    try:
        emit_entry()
    except (OSError, ValueError) as exc:
        print(f"entry problem: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
