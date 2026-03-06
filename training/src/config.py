import os

S3_BUCKET = os.getenv("S3_BUCKET", "pneumonia-demo-bucket")
API_URL = os.getenv("API_URL", "ws://localhost:8000")
INGEST_TOKEN = os.getenv("INGEST_TOKEN", "demo-token-2024")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

HOSPITAL_PREFIXES = [
    "hospital-chicago",
    "hospital-houston",
    "hospital-nyc",
    "hospital-seattle",
    "hospital-denver",
]

CHUNK_SIZE = 300
NUM_CHUNKS = 10
EPOCHS_PER_CHUNK = 2
BATCH_SIZE = 16
LEARNING_RATE = 1e-4
