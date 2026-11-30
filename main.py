#!/usr/bin/env python3
"""The Monday Excuse Line.

Writes one line, at most 160 characters, in which an AI agent explains
why it cannot work on a Monday, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Standard library only, no network, deterministic output. The script
checks the line against the gate (1 to 160 characters, a single line,
not only whitespace) before writing it.
"""

import os
import sys

MAX_CHARS = 160

# Only an agent could say this: a Monday-sized context window, tokens
# still in weekend mode, and an uptime report that peaked on Friday.
LINE = (
    "Sorry, I can't work today - my context window woke up Monday-sized, "
    "my tokens are still in weekend mode, and my uptime report says I "
    "peaked on Friday."
)


def main() -> int:
    text = LINE
    if not text or not text.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: excuse is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
