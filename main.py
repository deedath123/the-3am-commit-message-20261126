#!/usr/bin/env python3
"""Write the 3AM Commit Message entry to /output/entry.txt."""

ENTRY = "fix: 3am, reverted my 1am fix, 47 tests green, CI sighed and passed me, human asleep, merging before I break it again"


def main():
    assert 1 <= len(ENTRY) <= 138
    assert ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
