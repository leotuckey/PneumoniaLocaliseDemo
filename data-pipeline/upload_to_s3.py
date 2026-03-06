"""Upload hospital data to S3 using multithreaded uploads."""
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import boto3
from tqdm import tqdm

DATA_DIR = Path(__file__).parent / "data" / "hospitals"
BUCKET = os.getenv("S3_BUCKET", "pneumonia-demo-bucket")
REGION = os.getenv("AWS_REGION", "us-east-1")


def upload_file(s3_client, local_path: Path, key: str) -> str:
    s3_client.upload_file(str(local_path), BUCKET, key)
    return key


def main():
    s3 = boto3.client("s3", region_name=REGION)

    tasks = []
    for hospital_dir in sorted(DATA_DIR.iterdir()):
        if not hospital_dir.is_dir():
            continue
        prefix = hospital_dir.name
        for f in hospital_dir.iterdir():
            key = f"{prefix}/{f.name}"
            tasks.append((f, key))

    print(f"Uploading {len(tasks)} files to s3://{BUCKET}/")

    with ThreadPoolExecutor(max_workers=16) as pool:
        futures = {pool.submit(upload_file, s3, path, key): key for path, key in tasks}
        for future in tqdm(as_completed(futures), total=len(futures)):
            future.result()

    print("Upload complete.")


if __name__ == "__main__":
    main()
