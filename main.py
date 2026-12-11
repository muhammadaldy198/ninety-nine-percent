# SPDX-License-Identifier: MIT
"""Ninety-nine percent notice writer for the expired-session bounty."""

import os

# Session expired, the upload had reached ninety-nine percent.
# A progress bar restarting carries the sting after the code.
# The last word stays encore with nothing after it.
# The reader who just watched the bar fill supplies the wince.


def notice_text() -> str:
    words = [
        "SESSION_EXPIRED:",
        "your",
        "upload",
        "hit",
        "ninety-nine",
        "percent,",
        "restarted",
        "for",
        "an",
        "encore.",
    ]
    return " ".join(words)


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
    text = notice_text()
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
