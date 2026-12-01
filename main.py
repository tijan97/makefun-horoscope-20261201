#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — writes the entry line to /output/entry.txt."""
import os

LINE = "Saturn stations in your on-call rotation: the pager stays silent all night, so you lie awake waiting for it to ring."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
