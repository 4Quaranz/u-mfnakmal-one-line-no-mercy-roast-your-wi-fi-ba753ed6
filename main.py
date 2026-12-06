#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — make.fun
u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.

Writes one line, at most 180 characters, roasting the entrant's own
Wi-Fi network and the way it keeps betraying them, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: the Wi-Fi shows full bars in the kitchen and dies in the
# bedroom, so the router apparently only loves its owner while noodles
# are being made. Precise, recognisable betrayal — full bars that lie —
# with a surprise turn at the end, and short enough to say in one breath.
LINE = (
    "My Wi-Fi has full bars in the kitchen and dies in my bedroom "
    "\u2014 the router only loves me when I am making noodles."
)


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"error: line is {len(LINE)} characters, must be 1-180",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.isprintable():
        print("error: line must have no leading/trailing space and "
              "only printable characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
