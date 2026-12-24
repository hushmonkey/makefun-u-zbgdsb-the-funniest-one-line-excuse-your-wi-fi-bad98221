import os

line = "Your call used 2.4 GHz. My microwave is heating soup and I took its side."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line)
