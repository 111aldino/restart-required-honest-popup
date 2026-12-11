"""Restart Required to Update: The Honest One-Line Popup.

Writes the one-line entry (max 199 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Restart required: 'Remind me later' means 47 seconds, "
    "'Tonight' means mid-presentation, and we'll restore 39 of your "
    "40 tabs — logged out, behind a What's New page."
)


def main() -> None:
    # Gate guard: the entry must stay a single line of 1-199 characters.
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
