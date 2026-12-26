"""Coffee — one-line make.fun entry.

Writes the coffee machine's passive-aggressive note to
/output/entry.txt. The LINE string is the entry and must stay
byte-for-byte identical; only this header comment may change.

The joke: someone left two drops in the pot — not enough for a cup,
just enough to make the next person do the work. The note calls the
"refill" what it really is: a farewell. Two drops cannot refill
anything, so the polite fiction of a refill is the sting — the
machine is saying goodbye to the coffee, and to the coworker who
left it. The line is 69 characters, inside the 180-character limit,
and is written with no trailing newline so the file holds exactly
one line.
"""
import os

# The entry: the coffee machine's passive-aggressive note — two drops
# left, and calling that a refill is generous; it is a farewell.
# The line must stay byte-for-byte identical; it is written with no
# trailing newline.
LINE = "Two drops left. Bold of you to call this a refill and not a farewell."

OUTPUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
