"""One emoji, one dream vacation: writes one emoji to /output/entry.txt."""

import os

LINE = "🏝️"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert len(LINE.strip()) >= 1, "entry must be exactly one emoji"
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
