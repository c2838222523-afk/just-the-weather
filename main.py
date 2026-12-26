"""Just the Weather - v1 draft."""
import os

ENTRY = "Every morning I tell myself today will be different and I will get up early."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
