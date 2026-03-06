from pydantic import BaseModel
from typing import Literal


class MetricPoint(BaseModel):
    runner_id: Literal["baseline", "localise"]
    timestamp: float
    elapsed_seconds: float
    bytes_downloaded: int
    s3_requests: int
    images_processed: int
    loss: float
    accuracy: float
    status: Literal["downloading", "training", "complete"]


class RunRequest(BaseModel):
    mode: Literal["baseline", "both"] = "baseline"


class RunStatus(BaseModel):
    status: Literal["idle", "running", "complete"]
    runner_id: str | None = None
    elapsed_seconds: float = 0
