"""The Worst Pizza Topping — make.fun entry.

Writes a single line (1-200 chars, no trailing newline) pitching a
terrible pizza topping to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

ENTRY = "The Aquarium Pizza: topped with gravel from the goldfish bowl, crunchy and faintly fishy, and the fish is still in there, judging you."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
# Gate: entry must be 1-200 chars, a single line, no trailing newline.
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
