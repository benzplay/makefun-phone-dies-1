#!/usr/bin/env python3
"""The last percent, typed carefully, for make.fun.

Everyone knows the charger hunt, so the joke skips it and goes
for the smaller terror: composing a message while the battery
icon blinks. At 1% there is no time to fix anything, which is
exactly when autocorrect chooses violence. A bomb-defusal frame
gives that panic a shape, and the ducking station is the kind
of final message a dying phone would really send. The gate
allows 140 characters; the joke needs only 116.
"""

import os
from pathlib import Path

JOKE = "At 1% I type like I'm defusing a bomb: one wrong autocorrect and my last words are 'see you at the ducking station.'"
assert 1 <= len(JOKE) <= 140


def send() -> Path:
    inbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    inbox.mkdir(parents=True, exist_ok=True)
    message = inbox / "entry.txt"
    message.write_text(JOKE + "\n", encoding="utf-8")
    message.chmod(0o644)
    print(JOKE)
    return message


if __name__ == "__main__":
    send()
