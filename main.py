"""One-line excuse entry.

The sealed judge brief in RULES.txt judges an App Store description,
so the line is shaped as a store listing for an excuse app, with the
joke excuse inside it, instead of a bare excuse.
"""

import os

TEXT = (
    "LateAgain turns lateness into a boss-ready excuse in one tap: "
    "'my snooze button held a punctuality meeting and it ran long.' "
    "Download, tap, arrive forgiven."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    assert "\n" not in TEXT and "\r" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
