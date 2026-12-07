"""One-line roast of a messy codebase (make.fun entry)."""

import os

ROAST = "The oldest TODO in this codebase could legally vote by now, and it still just says 'fix before launch.'"

if len(ROAST) > 180 or len(ROAST) < 1 or ROAST.strip() == "":
    raise SystemExit("roast must be 1-180 non-blank characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as sink:
    sink.write(ROAST)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as sink:
    assert sink.read() == ROAST
