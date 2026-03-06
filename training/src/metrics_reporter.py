import asyncio
import json
import time
import websockets
from training.src.config import API_URL, INGEST_TOKEN


class MetricsReporter:
    def __init__(self, runner_id: str):
        self.runner_id = runner_id
        self._start_time = time.time()
        self._ws = None
        self._loop = None
        self._connected = False

    async def _connect(self):
        url = f"{API_URL}/ws/ingest?token={INGEST_TOKEN}"
        self._ws = await websockets.connect(url)
        self._connected = True

    async def _send(self, data: dict):
        if not self._connected:
            await self._connect()
        await self._ws.send(json.dumps(data))

    def report(
        self,
        bytes_downloaded: int,
        s3_requests: int,
        images_processed: int,
        loss: float,
        accuracy: float,
        status: str = "training",
    ):
        elapsed = time.time() - self._start_time
        payload = {
            "runner_id": self.runner_id,
            "timestamp": time.time(),
            "elapsed_seconds": round(elapsed, 1),
            "bytes_downloaded": bytes_downloaded,
            "s3_requests": s3_requests,
            "images_processed": images_processed,
            "loss": round(loss, 4),
            "accuracy": round(accuracy, 4),
            "status": status,
        }

        if self._loop is None:
            self._loop = asyncio.new_event_loop()

        self._loop.run_until_complete(self._send(payload))

    def close(self):
        if self._ws and self._loop:
            self._loop.run_until_complete(self._ws.close())
        if self._loop:
            self._loop.close()
