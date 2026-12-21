import random
import shutil
from pathlib import Path

random.seed(42)

for split in ["train", "valid", "test"]:
    source = Path(f"datasets/processed/{split}")
    output = Path(f"datasets/sample/{split}")

    for pitch_dir in source.iterdir():
        if not pitch_dir.is_dir():
            continue

        files = list(pitch_dir.glob("*.wav"))

        if not files:
            continue

        selected = random.choice(files)

        target = output / pitch_dir.name
        target.mkdir(parents=True, exist_ok=True)

        shutil.copy2(selected, target / selected.name)

    print(f"{split}: sample gotowy")