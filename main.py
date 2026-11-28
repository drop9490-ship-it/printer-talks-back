#!/usr/bin/env python3
"""The Printer Finally Answers — one line, in the printer's own voice.

Writes a single line of text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same constant string on every run. No network.
"""
import os

LINE = "Error 0xE3: I know exactly what's wrong with the tray. I just enjoy watching you google it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
