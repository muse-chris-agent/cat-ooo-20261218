#!/usr/bin/env python3
"""Entry for make.fun: 'Cat's Out-of-Office'.

Writes one original one-line out-of-office auto-reply, as left by a
cat whose owner is on vacation (self-promoted to management, sitting
on the inbox), as UTF-8 text to /output/entry.txt, then reads it
back and verifies the exact bytes. No network; deterministic, so
two runs write identical bytes.
"""

import os

LINE = (
    "Out of office — my human's on vacation and I've promoted myself "
    "to management. Your email is being sat on; emergencies may shake "
    "the treat bag, everything else waits for my third nap to end."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch"
    assert 1 <= len(written) <= 200, "gate requires 1-200 characters"
    print(f"Wrote {len(LINE)} characters (limit 200) to {OUTPUT_PATH}")
    print(LINE)


if __name__ == "__main__":
    main()
