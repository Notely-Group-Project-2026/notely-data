import csv
from pathlib import Path

for split in ["train", "valid", "test"]:
    folder = Path(f"datasets/processed/{split}")

    with open(folder / "metadata.csv") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        path = folder / row["path"]

        if not path.exists():
            print("Brak pliku:", path)

    print(split, "Liczba nagrań:", len(rows))