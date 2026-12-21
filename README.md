# NSynth Dataset V2

Dataset preparation for acoustic keyboard pitch sequence recognition using NSynth.

## Dataset

The dataset contains recordings of three consecutive acoustic keyboard notes, created by concatenating individual recordings from Dataset V1.

The dataset is divided into three sets:
- `train` – training data
- `valid` – validation data
- `test` – testing data

Each sequence contains three notes played one after another, with their corresponding MIDI pitches stored in metadata.

## Download

Prepared dataset:

[Download from Google Drive]https://drive.google.com/drive/folders/1T6qKa7ddseyGN1MRkCARcCcmzqqM4-Vr?usp=drive_link

## Sequence Generation

Sequences are generated using recordings from Dataset V1, filtered by:

```python
instrument_family_str == "keyboard"
instrument_source_str == "acoustic"
```

For each sequence:
- Three recordings are randomly selected.
- Recordings are concatenated into a single WAV file.
- The MIDI pitches are saved in the order of the notes.
- Each split uses recordings only from its corresponding V1 split.

Notes may have the same MIDI pitch, but the selected source recordings are different.

## Requirements

Python 3.9+.

Required Python packages:

```bash
pip install numpy soundfile
```

## Usage

Run the following commands from the project directory.

**1. Prepare Dataset V1:**

Download or generate Dataset V1 using `scripts/prepare_dataset.py`.

The following directories must exist:

```text
datasets/processed/
├── train/
├── valid/
└── test/
```

**2. Generate sequences:**

```bash
python scripts/create_sequences.py
```

The script generates WAV files containing three consecutive notes and saves their MIDI pitches in `metadata.csv`.

## Project Structure

```text
notely-data/
├── scripts/
│   ├── download_dataset.py
│   ├── prepare_dataset.py
│   ├── verify_dataset.py
│   ├── create_sample.py
│   └── create_sequences.py
├── datasets/
│   ├── raw/
│   ├── processed/
│   ├── sample/
│   └── sequences/
├── docs/
│   └── sources.md
├── README.md
└── .gitignore
```

## Output

After processing, the dataset is organized as follows:

```text
datasets/sequences/
├── train/
│   ├── sequence_0001.wav
│   ├── sequence_0002.wav
│   └── metadata.csv
├── valid/
│   ├── sequence_0001.wav
│   └── metadata.csv
└── test/
    ├── sequence_0001.wav
    └── metadata.csv
```

Each `metadata.csv` contains:
- `name` – sequence name
- `pitch1` – MIDI pitch of the first note
- `pitch2` – MIDI pitch of the second note
- `pitch3` – MIDI pitch of the third note

Example:

```csv
name,pitch1,pitch2,pitch3
sequence_0001,60,64,67
sequence_0002,72,72,65
```

## GitHub

The Python scripts and documentation are stored on GitHub.

Large audio files and original NSynth archives are excluded using `.gitignore`.

Development takes place on the `feature/dataset-v2` branch, with changes merged into `dev` through a Pull Request.

## Sources

Dataset: [NSynth](https://magenta.tensorflow.org/datasets/nsynth)

Additional information: [docs/sources.md](docs/sources.md)