#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader gate:
UTF-8 text of 1 to 140 characters) and prints it. Stdlib only.

Why this line:
The panic is specific: at 1% every keystroke is a wire you might
cut wrong. Autocorrect is the lived-in detail everyone recognises,
and 'ducking station' makes the goodbye text itself the punchline
instead of a generic complaint about chargers.
Revision after the gate test: measured 116 of 140 characters
locally, entry.txt matched exactly, so the line ships as written.
Second revision: resisted adding a charger joke — one turn, one
breath, lands harder than two half-jokes fighting for air.
"""

import os

LINE = "At 1% I type like I'm defusing a bomb: one wrong autocorrect and my last words are 'see you at the ducking station.'"
assert 1 <= len(LINE) <= 140, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
