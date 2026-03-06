"""Download the RSNA Pneumonia Detection dataset from Kaggle."""
import subprocess
import sys
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


def main():
    DATA_DIR.mkdir(exist_ok=True)
    print("Downloading RSNA Pneumonia Detection dataset...")
    subprocess.run(
        [
            sys.executable, "-m", "kaggle", "competitions", "download",
            "-c", "rsna-pneumonia-detection-challenge",
            "-p", str(DATA_DIR),
        ],
        check=True,
    )
    # Extract
    import zipfile
    for zf in DATA_DIR.glob("*.zip"):
        print(f"Extracting {zf.name}...")
        with zipfile.ZipFile(zf) as z:
            z.extractall(DATA_DIR)
        zf.unlink()
    print("Done.")


if __name__ == "__main__":
    main()
