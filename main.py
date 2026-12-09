#!/usr/bin/env python3
import os

LINE = "A grey tabby who yowls at the fridge at 2 a.m., then licks the condensation off one beer bottle like it's his tax."
DEFAULT_OUTPUT = os.path.join(os.sep, "output", "entry.txt")

def main():
    out = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
