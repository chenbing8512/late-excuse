import os

LINE = "My alarm didn't go off because my phone was busy updating itself overnight to a version that still can't wake me up."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(LINE)} characters to /output/entry.txt")
