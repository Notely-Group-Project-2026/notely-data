import json
import tarfile
import shutil
import csv
from pathlib import Path

for split in ["train", "valid", "test"]:
    archive = f"datasets/raw/nsynth-{split}.jsonwav.tar.gz"
    output = Path(f"datasets/processed/{split}")
    output.mkdir(parents=True, exist_ok=True)

    rows = []

    with tarfile.open(archive, "r:gz") as tar:
        files = {f.name: f for f in tar.getmembers() if f.isfile()}
        json_path = next(n for n in files if n.endswith("/examples.json"))
        root = json_path.rsplit("/", 1)[0]

        examples = json.load(tar.extractfile(files[json_path]))

        for name, info in examples.items():
            if info["instrument_family_str"] != "keyboard":
                continue

            if info["instrument_source_str"] != "acoustic":
                continue

            pitch = info["pitch"]
            source = f"{root}/audio/{name}.wav"
            target = output / str(pitch) / f"{name}.wav"

            target.parent.mkdir(parents=True, exist_ok=True)

            with tar.extractfile(files[source]) as src:
                with open(target, "wb") as dst:
                    shutil.copyfileobj(src, dst)

            rows.append([name, pitch, str(target.relative_to(output))])

    with open(output / "metadata.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "pitch", "path"])
        writer.writerows(rows)

    print(split, len(rows))