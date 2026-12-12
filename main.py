import os

ENTRY = "Restart required: I picked the exact moment you opened 40 unsaved tabs and finally found your flow — you're welcome. [Postpone] [Surrender]"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
