#!/usr/bin/env python3
"""Write one late-for-work excuse to /output/entry.txt.

Stdlib only. The gate is 1-140 characters of UTF-8 text.
"""

import os

ENTRY = "My GPS rerouted me through three towns I've never heard of to avoid a traffic jam that didn't exist."

# Why this line: it stays on subject (a late arrival, told to the boss),
# and the joke lands inside the line itself — the twist is the last four
# words. The detail is specific instead of stock: not "traffic", but a
# GPS confidently detouring through three towns the driver has never
# heard of, all to dodge a jam that never existed. It reads straight-faced
# enough that a boss has heard some version of it, while the punchline
# quietly blames the machine, not the driver. At 100 characters it is
# tight enough to get in one read, with nothing left to trim.

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
