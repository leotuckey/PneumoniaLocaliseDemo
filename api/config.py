import os

INGEST_TOKEN = os.getenv("INGEST_TOKEN", "demo-token-2024")
TRAINING_INSTANCE_ID = os.getenv("TRAINING_INSTANCE_ID", "")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
