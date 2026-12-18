"""One Line: The Fridge at Midnight.

Writes one sentence (1-280 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output).
"""

import os

LINE = (
    "I opened the fridge at midnight and stared at the same leftovers "
    "I'd rejected at nine, quietly disappointed they hadn't used the "
    "evening to become a better idea."
)


def validate(line):
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
