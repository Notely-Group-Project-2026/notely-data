import urllib.request
from pathlib import Path


url = "http://download.magenta.tensorflow.org/datasets/nsynth/"
folder = Path("datasets/raw")
folder.mkdir(parents=True, exist_ok=True)

for split in ["train", "valid", "test"]:
    name = f"nsynth-{split}.jsonwav.tar.gz"
    path = folder / name

    if not path.exists():
        print("Pobieranie:", name)
        urllib.request.urlretrieve(url + name, path)