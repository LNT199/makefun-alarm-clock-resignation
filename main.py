#!/usr/bin/env python3
"""One-line resignation letter from an overworked alarm clock."""

from pathlib import Path

ENTRY = "Please accept my two weeks' notice: at 9 minutes each, your 2,240 snoozes already served 14 days, so my last ring was yesterday; your HR processed my offboarding and scheduled yours for 8:00 today."

OUT_PATH = Path("/output/entry.txt")


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
