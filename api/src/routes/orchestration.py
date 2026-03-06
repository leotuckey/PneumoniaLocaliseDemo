from fastapi import APIRouter
from api.src.models.schemas import RunRequest, RunStatus
from api.src.services.ec2_manager import EC2Manager

router = APIRouter()
ec2 = EC2Manager()

_current_status = {"status": "idle", "command_id": None}


@router.post("/run")
async def start_run(req: RunRequest):
    try:
        cmd_id = ec2.start_training(runner=req.mode)
        _current_status["status"] = "running"
        _current_status["command_id"] = cmd_id
        return {"status": "started", "command_id": cmd_id}
    except RuntimeError as e:
        return {"status": "error", "message": str(e)}


@router.post("/stop")
async def stop_run():
    ec2.stop_training()
    _current_status["status"] = "idle"
    _current_status["command_id"] = None
    return {"status": "stopped"}


@router.get("/status")
async def get_status():
    return RunStatus(status=_current_status["status"])
