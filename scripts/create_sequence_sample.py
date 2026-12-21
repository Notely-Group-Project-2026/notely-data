from pathlib import Path
import csv
import random
import shutil

SOURCE = Path("datasets/sequences")
TARGET = Path("datasets/sequence_sample")

random.seed(42)

for split in ["train", "valid", "test"]:
    source = SOURCE / split
    target = TARGET / split

    target.mkdir(parents=True, exist_ok=True)

    with open(source / "metadata.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        columns = reader.fieldnames

    selected = random.sample(rows, min(20, len(rows)))

    for row in selected:
        name = row["name"]
        shutil.copy2(source / name, target / name)

    with open(target / "metadata.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(selected)

    print(f"{split}: {len(selected)} sequences")