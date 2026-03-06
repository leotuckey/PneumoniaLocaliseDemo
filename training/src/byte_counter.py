import threading
import boto3
from training.src.config import S3_BUCKET, AWS_REGION


class ByteCounter:
    def __init__(self):
        self._lock = threading.Lock()
        self.total_bytes = 0
        self.total_requests = 0
        self._s3 = boto3.client("s3", region_name=AWS_REGION)

    def download_file(self, key: str, local_path: str) -> int:
        response = self._s3.get_object(Bucket=S3_BUCKET, Key=key)
        body = response["Body"].read()
        size = len(body)

        with open(local_path, "wb") as f:
            f.write(body)

        with self._lock:
            self.total_bytes += size
            self.total_requests += 1

        return size

    def list_objects(self, prefix: str, max_keys: int = 1000) -> list[str]:
        with self._lock:
            self.total_requests += 1

        response = self._s3.list_objects_v2(
            Bucket=S3_BUCKET, Prefix=prefix, MaxKeys=max_keys
        )
        return [obj["Key"] for obj in response.get("Contents", [])]

    @property
    def stats(self) -> dict:
        with self._lock:
            return {
                "total_bytes": self.total_bytes,
                "total_requests": self.total_requests,
            }
