import json
from pathlib import Path
from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

GOLDEN_RUN_PATH = Path(__file__).parent.parent / "replay" / "golden_run.json"


@router.get("/replay-data")
async def get_replay_data():
    if not GOLDEN_RUN_PATH.exists():
        return JSONResponse({"error": "No golden run data found"}, status_code=404)
    data = json.loads(GOLDEN_RUN_PATH.read_text())
    return data
