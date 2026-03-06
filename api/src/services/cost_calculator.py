EC2_COST_PER_HOUR = 0.526  # g4dn.xlarge on-demand
S3_GET_COST_PER_1000 = 0.0004
S3_TRANSFER_COST_PER_GB = 0.09


def compute_cost(elapsed_seconds: float, s3_requests: int, bytes_downloaded: int) -> float:
    ec2 = (elapsed_seconds / 3600) * EC2_COST_PER_HOUR
    s3_get = (s3_requests / 1000) * S3_GET_COST_PER_1000
    s3_transfer = (bytes_downloaded / 1e9) * S3_TRANSFER_COST_PER_GB
    return ec2 + s3_get + s3_transfer
