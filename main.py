import os

# Intent: a literal star rating, the brief's own 6:30 shriek, and a second
# device that keeps filing the wake-up as a crash I somehow survived.
LINE = "Four stars: its 6:30 shriek is so violent my watch keeps asking if I survived the crash."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(LINE + "\n")
