"""Split RSNA dataset into 5 hospital groups with balanced pneumonia prevalence."""
import csv
import random
import shutil
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
STAGE1_DIR = DATA_DIR / "stage_2_train_images"
OUTPUT_DIR = DATA_DIR / "hospitals"

HOSPITALS = ["chicago", "houston", "nyc", "seattle", "denver"]


def main():
    labels_path = DATA_DIR / "stage_2_train_labels.csv"
    if not labels_path.exists():
        print(f"Labels file not found: {labels_path}")
        return

    df = pd.read_csv(labels_path)
    # Get unique patient IDs with their pneumonia status
    patients = df.groupby("patientId")["Target"].max().reset_index()
    patients = patients.sample(frac=1, random_state=42).reset_index(drop=True)

    # Stratified split
    positive = patients[patients["Target"] == 1]
    negative = patients[patients["Target"] == 0]

    for i, hospital in enumerate(HOSPITALS):
        hospital_dir = OUTPUT_DIR / f"hospital-{hospital}"
        hospital_dir.mkdir(parents=True, exist_ok=True)

        pos_chunk = positive.iloc[i * len(positive) // 5 : (i + 1) * len(positive) // 5]
        neg_chunk = negative.iloc[i * len(negative) // 5 : (i + 1) * len(negative) // 5]
        hospital_patients = pd.concat([pos_chunk, neg_chunk])

        # Copy DICOM files
        manifest = []
        for _, row in hospital_patients.iterrows():
            pid = row["patientId"]
            src = STAGE1_DIR / f"{pid}.dcm"
            if src.exists():
                dst = hospital_dir / f"{pid}.dcm"
                shutil.copy2(src, dst)
                manifest.append({"patientId": pid, "target": row["Target"]})

        # Write manifest
        manifest_df = pd.DataFrame(manifest)
        manifest_df.to_csv(hospital_dir / "manifest.csv", index=False)
        print(f"{hospital}: {len(manifest)} images ({pos_chunk.shape[0]} positive)")

    print("Done splitting into hospitals.")


if __name__ == "__main__":
    main()
