"""Record a live training run's metrics to golden_run.json for replay mode."""
import asyncio
import json
import sys
import websockets


async def record(api_url: str, output_path: str):
    ws_url = api_url.replace("http", "ws") + "/ws/dashboard"
    baseline = []
    localise = []

    print(f"Connecting to {ws_url}...")
    async with websockets.connect(ws_url) as ws:
        print("Recording metrics. Press Ctrl+C to stop.")
        try:
            while True:
                msg = json.loads(await ws.recv())
                runner = msg.get("runner_id")
                point = {
                    "elapsed_seconds": msg["elapsed_seconds"],
                    "bytes_downloaded": msg["bytes_downloaded"],
                    "s3_requests": msg["s3_requests"],
                    "images_processed": msg["images_processed"],
                    "loss": msg["loss"],
                    "accuracy": msg["accuracy"],
                    "status": msg["status"],
                }
                if runner == "baseline":
                    baseline.append(point)
                elif runner == "localise":
                    localise.append(point)

                if msg["status"] == "complete":
                    print(f"{runner} complete.")
                    if baseline and localise:
                        break
        except KeyboardInterrupt:
            print("\nStopping recording.")

    data = {"baseline": baseline, "localise": localise}
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved {len(baseline)} baseline + {len(localise)} localise points to {output_path}")


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"
    out = sys.argv[2] if len(sys.argv) > 2 else "api/src/replay/golden_run.json"
    asyncio.run(record(url, out))
