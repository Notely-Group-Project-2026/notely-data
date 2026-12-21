import random
import csv
import soundfile as sf
import numpy as np
from pathlib import Path

random.seed(42)

for split in ["train", "valid", "test"]:
    source = Path(f"datasets/processed/{split}")
    output = Path(f"datasets/sequences/{split}")
    output.mkdir(parents=True, exist_ok=True)

    files = list(source.rglob("*.wav"))
    rows = []

    for i in range(1000):
        selected = random.sample(files, 3)

        audio = []
        pitches = []

        for path in selected:
            x, sr = sf.read(path)
            audio.append(x)
            pitches.append(int(path.parent.name))

        combined = np.concatenate(audio)

        name = f"sequence_{i}.wav"
        sf.write(output / name, combined, sr)

        rows.append([name, *pitches])

    with open(output / "metadata.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "pitch1", "pitch2", "pitch3"])
        writer.writerows(rows)

    print(split, len(rows))