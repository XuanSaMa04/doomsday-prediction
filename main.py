import os

# One-line entry for make.fun: write the entry text to /output/entry.txt
# No trailing newline: the gate counts characters, so write the line exactly.
LINE = "The world won't end in fire or ice — it'll end when my phone hits 1% during an 8am lecture and the charger is in the other building"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
