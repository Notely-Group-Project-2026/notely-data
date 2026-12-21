# NSynth Dataset v1

Dataset preparation for acoustic keyboard pitch classification using NSynth.

## Dataset

The dataset contains recordings of acoustic keyboard instruments, grouped by MIDI pitch.

The original NSynth dataset is divided into three sets:
- `train` – training data
- `valid` – validation data
- `test` – testing data

## Download

Prepared dataset:

[Download from Google Drive] https://drive.google.com/drive/folders/1q9taU0nIc7QQn0wVAuYFJ37svGmvgAwa?usp=drive_link

## Filtering

Recordings are selected using two conditions:

```python
instrument_family_str == "keyboard"
instrument_source_str == "acoustic"
```

Selected WAV files are saved in folders named by MIDI pitch.

## Requirements

Python 3.9+.

No additional Python packages are required.

## Usage

Run the following commands from the project directory.

**1. Download the original NSynth dataset:**

```bash
python scripts/download_dataset.py
```

**2. Extract the downloaded archives manually:**

Extract the `.tar.gz` files into `datasets/raw/` using 7-Zip or another archive manager.

Each extracted folder (`nsynth-train`, `nsynth-valid`, `nsynth-test`) should contain an `audio/` directory and an `examples.json` file.

**3. Filter and organize the recordings:**

```bash
python scripts/prepare_dataset.py
```

**4. Verify the prepared dataset:**

```bash
python scripts/verify_dataset.py
```

The original NSynth dataset is large and requires significant disk space.

**2. Filter and organize the recordings:**

```bash
python scripts/prepare_dataset.py
```

**3. Verify the prepared dataset:**

```bash
python scripts/verify_dataset.py
```

The original NSynth dataset is large and requires significant disk space.

## Project Structure

```text
nsynth-dataset-v1/
├── scripts/
│   ├── download_dataset.py
│   ├── prepare_dataset.py
│   └── verify_dataset.py
├── datasets/
│   ├── raw/
│   └── processed/
├── docs/
│   └── sources.md
├── README.md
└── .gitignore
```

## Output

After processing, the dataset is organized as follows:

```text
datasets/processed/
├── train/
│   ├── 60/
│   │   └── example.wav
│   ├── 61/
│   │   └── example.wav
│   └── metadata.csv
├── valid/
│   ├── <pitch>/
│   │   └── example.wav
│   └── metadata.csv
└── test/
    ├── <pitch>/
    │   └── example.wav
    └── metadata.csv
```

Each `metadata.csv` contains:
- `name` – recording name
- `pitch` – MIDI pitch
- `path` – relative path to the WAV file

## GitHub

The Python scripts and documentation are stored on GitHub.

Large audio files and original NSynth archives are excluded using `.gitignore`.

Development takes place on the `feature/dataset-v1` branch, with changes merged into `dev` through a Pull Request.

## Sources

Dataset: [NSynth](https://magenta.tensorflow.org/datasets/nsynth)

Additional information: [docs/sources.md](docs/sources.md)