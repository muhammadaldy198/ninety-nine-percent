# SPDX-License-Identifier: MIT
"""Self-check for the ninety-nine percent notice."""

from main import notice_text


def main() -> None:
    text = notice_text()
    assert text == "SESSION_EXPIRED: your upload hit ninety-nine percent, restarted for an encore."
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    assert text.endswith("encore.")
    print("ninety-nine percent checks passed:", text)


if __name__ == "__main__":
    main()
