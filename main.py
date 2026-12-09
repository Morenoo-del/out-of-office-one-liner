"""Out-of-Office One-Liner Showdown entry.

Writes one warm, funny out-of-office line to /output/entry.txt.
The line is baked in as a constant: the grader sandbox has no network,
so nothing is fetched at run time.
"""

import os
import sys

ENTRY = (
    # Concrete image (ocean air, sunburn) + a dry twist at the end:
    # the reply lands like a real person wrote it, not a template.
    "Out trading emails for ocean air \u2014 back Tuesday, sunburned and smiling, "
    "and I'll reply like I actually missed you."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    line = ENTRY.strip()
    if not line or len(line) > 120:
        print(f"entry is {len(line)} chars; must be 1-120", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
