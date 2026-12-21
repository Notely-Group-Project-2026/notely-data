import json
import shutil
import csv
from pathlib import Path

for split in ["train", "valid", "test"]:
    source = Path(f"datasets/raw/nsynth-{split}")
    output = Path(f"datasets/processed/{split}")

    output.mkdir(parents=True, exist_ok=True)

    with open(source / "examples.json", encoding="utf-8") as f:
        examples = json.load(f)

    rows = []

    selected = {
        name: info["pitch"]
        for name, info in examples.items()
        if info["instrument_family_str"] == "keyboard"
        and info["instrument_source_str"] == "acoustic"
    }

    print(f"\n{split}: wybrano {len(selected)} nagrań", flush=True)

    for name, pitch in selected.items():
        wav = source / "audio" / f"{name}.wav"
        target = output / str(pitch) / f"{name}.wav"

        if not wav.exists():
            raise FileNotFoundError(f"Brakuje pliku: {wav}")

        target.parent.mkdir(parents=True, exist_ok=True)

        if not target.exists() or target.stat().st_size != wav.stat().st_size:
            shutil.copy2(wav, target)

        rows.append([name, pitch, str(target.relative_to(output))])

        if len(rows) % 500 == 0:
            print(f"{split}: {len(rows)}/{len(selected)}", flush=True)

    with open(output / "metadata.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "pitch", "path"])
        writer.writerows(rows)

    print(f"{split}: gotowe, {len(rows)} nagrań", flush=True)