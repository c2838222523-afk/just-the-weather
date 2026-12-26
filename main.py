"""Just the Weather.

Why this line: the lie is tiny and specific - "just check the weather" -
then the recognizable slide into twenty minutes in bed reading about a
town never to be visited, while the coffee goes cold on the counter.
Concrete detail and a human voice, not a slogan about mornings.
"""
import os

ENTRY = (
    "Every morning I say I'll just check the weather, then I spend "
    "twenty minutes in bed reading about a town I'll never visit "
    "while my coffee goes cold on the counter."
)

assert 1 <= len(ENTRY) <= 240, len(ENTRY)
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(len(ENTRY))
print(ENTRY)
