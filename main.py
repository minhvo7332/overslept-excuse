#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — make.fun entry (program/v1).

Writes one line of comedy — the funniest excuse for oversleeping,
120 characters at most — to /output/entry.txt.

The line, two beats plus a counted consequence:
  beat 1: the alarm unionizes at 6 a.m. and goes on strike
          (fresh twist on the reheated "alarm didn't go off")
  beat 2: the sleeper honors the picket line until noon
          (concrete, counted consequence: 6 a.m. -> noon)
"""

import os
import sys

# The excuse. 86 characters, well inside the 1-120 gate; ASCII only,
# so bytes == characters and the tie-break on smaller text favours us.
LINE = "My alarm unionized at 6 a.m. and went on strike; I honored the picket line until noon."


def main() -> int:
    # Gate check, same bounds the sealed scorer enforces: UTF-8 text,
    # 1 to 120 characters, not only white space.
    text = LINE.strip()
    if not (1 <= len(text) <= 120):
        print(f"line is {len(text)} characters, must be 1-120", file=sys.stderr)
        return 1
    if not text:
        print("line is empty", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # umask 022 so everything we create is world-readable: make.fun
    # reads the outputs as another user than the one the program runs as.
    os.umask(0o022)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, so the gate's
    # 1-120 character count sees 86 characters, nothing extra.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
