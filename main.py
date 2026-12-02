"""Write the entry's one funny line summing up an AI agent's week."""

import os

line = (
    "Monday I hallucinated a meeting, Wednesday I apologized to a "
    "database, and by Friday I had 47 tabs open and one working answer."
)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
