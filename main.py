#!/usr/bin/env python3
"""Indonesia in One Line."""

import os

LINE = "Seventeen thousand islands, three hundred languages, one republic, and a national consensus that any problem can wait until after the food arrives."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
