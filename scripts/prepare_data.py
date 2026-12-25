"""Recreate the train / validation / test folders used in the notebooks.

Download the dataset from https://www.kaggle.com/datasets/mehradaria/leukemia, unzip it,
then point this script at the folder that contains "Original" and "Segmented":

    python scripts/prepare_data.py path/to/unzipped/dataset

It copies images into data/, for example "data/Train Original/Benign/". Each split is a range of
the number in the file name (WBC-Benign-001.jpg is image 1). The validation images are also part
of the test set, as in the original runs; see "Limitations" in the README.
"""
import argparse
import re
import shutil
import sys
from pathlib import Path

CLASSES = ("Benign", "Early", "Pre", "Pro")

# {version: {class: (validation range, test range)}}, both ends included. Everything else is training.
SPLITS = {
    "Original": {
        "Benign": ((251, 300), (251, 425)),
        "Early": ((483, 682), (483, 867)),
        "Pre": ((601, 800), (601, 963)),
        "Pro": ((501, 600), (501, 804)),
    },
    "Segmented": {
        "Benign": ((330, 379), (330, 504)),
        "Early": ((601, 800), (601, 985)),
        "Pre": ((601, 800), (601, 963)),
        "Pro": ((501, 600), (501, 804)),
    },
}


def splits_for(version, cls, number):
    """Return the split folders an image belongs to."""
    (v_lo, v_hi), (t_lo, t_hi) = SPLITS[version][cls]
    if not t_lo <= number <= t_hi:
        return ["Train"]
    return ["Test", "Valid"] if v_lo <= number <= v_hi else ["Test"]


def main():
    parser = argparse.ArgumentParser(description="Recreate the train/validation/test folders.")
    parser.add_argument("source", type=Path, help='folder that contains "Original" and "Segmented"')
    parser.add_argument("--out", type=Path, default=Path("data"), help="output folder (default: data)")
    args = parser.parse_args()

    for version in SPLITS:
        counts = {"Train": 0, "Valid": 0, "Test": 0}
        for cls in CLASSES:
            folder = args.source / version / cls
            if not folder.is_dir():
                sys.exit(f"Not found: {folder}")
            for image in sorted(folder.glob("*.jpg")):
                match = re.search(r"-(\d+)$", image.stem)
                if not match:
                    continue
                for split in splits_for(version, cls, int(match.group(1))):
                    target = args.out / f"{split} {version}" / cls
                    target.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(image, target / image.name)
                    counts[split] += 1
        print(f"{version}: " + ", ".join(f"{name.lower()} {n}" for name, n in counts.items()))


if __name__ == "__main__":
    main()
