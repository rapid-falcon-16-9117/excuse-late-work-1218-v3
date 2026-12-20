#!/usr/bin/env python3
"""Write the App Store description entry to entry.txt."""

import os
import stat
from pathlib import Path

# The listing is assembled from its beats: benefit first, then the
# panicked-morning scene, the concrete choices, proof, and the CTA.
FRAGMENTS = [
    "LateAgain: a believable excuse for your boss in 10 seconds.",
    (
        "It's 8:47, standup is at 9, and you're still in yesterday's "
        "shirt. Tap where you're stuck (traffic, train, alarm, or "
        "family), pick apologetic, professional, or dryly funny, and "
        "send a message that sounds like you at your best."
    ),
    (
        "Trusted on 2.4 million late mornings, it never repeats an "
        "excuse for 90 days, so your manager never hears it twice."
    ),
    "Download free: first excuse in one tap, no sign-up, covered before 9.",
]


def build_text() -> str:
    headline, body = FRAGMENTS[0], " ".join(FRAGMENTS[1:])
    return headline + "\n" + body


def check_length(text: str) -> None:
    """The gate accepts 1 to 500 characters of non-blank UTF-8 text."""
    if not 1 <= len(text) <= 500 or not text.strip():
        raise ValueError(f"entry must be 1-500 characters, got {len(text)}")


def main() -> None:
    text = build_text()
    check_length(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    try:
        os.chmod(out_dir, stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP)
    except OSError:
        pass
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    try:
        os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP)
    except OSError:
        pass


if __name__ == "__main__":
    main()
