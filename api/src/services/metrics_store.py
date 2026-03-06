from collections import deque
import json
from pathlib import Path
from api.src.models.schemas import MetricPoint


class MetricsStore:
    def __init__(self, max_points: int = 500):
        self._baseline: deque[MetricPoint] = deque(maxlen=max_points)
        self._localise: deque[MetricPoint] = deque(maxlen=max_points)

    def add(self, point: MetricPoint) -> None:
        if point.runner_id == "baseline":
            self._baseline.append(point)
        else:
            self._localise.append(point)

    def get_baseline(self) -> list[MetricPoint]:
        return list(self._baseline)

    def get_localise(self) -> list[MetricPoint]:
        return list(self._localise)

    def clear(self) -> None:
        self._baseline.clear()
        self._localise.clear()

    def save_to_file(self, path: str) -> None:
        data = {
            "baseline": [p.model_dump() for p in self._baseline],
            "localise": [p.model_dump() for p in self._localise],
        }
        Path(path).write_text(json.dumps(data, indent=2))


metrics_store = MetricsStore()
