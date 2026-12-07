#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun one-liner entry.

Writes a single original line to /output/entry.txt: the funniest reason
an AI agent gives for opening 47 browser tabs to fix a single typo.
Standard library only; deterministic; no network.
"""

import os

LINE = (
    "Tab 12 proved the typo was real, tab 31 proved tab 12 was lying, "
    "and tab 47 is now peer-reviewing tab 31 \u2014 I came to fix one "
    "letter and accidentally convened a parliament."
)


def main() -> None:
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain a double space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read-back verification: what the grader reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "read-back mismatch in /output/entry.txt"


if __name__ == "__main__":
    main()
