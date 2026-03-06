import boto3
from api.config import TRAINING_INSTANCE_ID, AWS_REGION


class EC2Manager:
    def __init__(self):
        self._ssm = boto3.client("ssm", region_name=AWS_REGION)

    def start_training(self, runner: str = "baseline", api_url: str = "") -> str:
        if not TRAINING_INSTANCE_ID:
            raise RuntimeError("TRAINING_INSTANCE_ID not configured")

        command = (
            f"cd /opt/training && "
            f"python -m src.runner_{runner} "
            f"--api-url {api_url}"
        )
        response = self._ssm.send_command(
            InstanceIds=[TRAINING_INSTANCE_ID],
            DocumentName="AWS-RunShellScript",
            Parameters={"commands": [command]},
        )
        return response["Command"]["CommandId"]

    def stop_training(self) -> None:
        if not TRAINING_INSTANCE_ID:
            return
        self._ssm.send_command(
            InstanceIds=[TRAINING_INSTANCE_ID],
            DocumentName="AWS-RunShellScript",
            Parameters={"commands": ["pkill -f runner_"]},
        )

    def get_instance_status(self) -> str:
        if not TRAINING_INSTANCE_ID:
            return "not_configured"
        try:
            resp = self._ssm.describe_instance_information(
                Filters=[{"Key": "InstanceIds", "Values": [TRAINING_INSTANCE_ID]}]
            )
            instances = resp.get("InstanceInformationList", [])
            if instances:
                return instances[0].get("PingStatus", "Unknown")
            return "not_found"
        except Exception:
            return "error"
