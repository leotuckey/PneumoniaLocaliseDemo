"""Chunking baseline runner.

Downloads chunks of DICOM files from S3, trains on each chunk, deletes, repeats.
This simulates the wasteful batch-download approach.
"""
import os
import random
import shutil
import time
import torch
from torch.utils.data import DataLoader

from training.src.config import (
    HOSPITAL_PREFIXES,
    CHUNK_SIZE,
    NUM_CHUNKS,
    EPOCHS_PER_CHUNK,
    BATCH_SIZE,
    LEARNING_RATE,
)
from training.src.model import create_model, get_criterion, get_optimizer
from training.src.dataset import ChestXRayDataset
from training.src.byte_counter import ByteCounter
from training.src.metrics_reporter import MetricsReporter

CHUNK_DIR = "/tmp/pneumonia_chunk"


def run():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = create_model().to(device)
    criterion = get_criterion()
    optimizer = get_optimizer(model, lr=LEARNING_RATE)

    counter = ByteCounter()
    reporter = MetricsReporter(runner_id="baseline")

    total_images = 0
    running_loss = 0.7
    running_acc = 0.5

    try:
        for chunk_idx in range(NUM_CHUNKS):
            # --- Download phase ---
            os.makedirs(CHUNK_DIR, exist_ok=True)

            # Gather keys from all hospitals
            all_keys = []
            for prefix in HOSPITAL_PREFIXES:
                keys = counter.list_objects(prefix)
                all_keys.extend(keys)

            # Sample a chunk
            chunk_keys = random.sample(all_keys, min(CHUNK_SIZE, len(all_keys)))

            reporter.report(
                bytes_downloaded=counter.total_bytes,
                s3_requests=counter.total_requests,
                images_processed=total_images,
                loss=running_loss,
                accuracy=running_acc,
                status="downloading",
            )

            for key in chunk_keys:
                filename = os.path.basename(key)
                counter.download_file(key, os.path.join(CHUNK_DIR, filename))

            reporter.report(
                bytes_downloaded=counter.total_bytes,
                s3_requests=counter.total_requests,
                images_processed=total_images,
                loss=running_loss,
                accuracy=running_acc,
                status="downloading",
            )

            # --- Training phase ---
            dataset = ChestXRayDataset(CHUNK_DIR)
            loader = DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True, num_workers=2)

            model.train()
            for epoch in range(EPOCHS_PER_CHUNK):
                epoch_loss = 0.0
                correct = 0
                total = 0

                for images, labels in loader:
                    images, labels = images.to(device), labels.to(device)
                    optimizer.zero_grad()
                    outputs = model(images)
                    loss = criterion(outputs, labels)
                    loss.backward()
                    optimizer.step()

                    epoch_loss += loss.item() * images.size(0)
                    preds = (torch.sigmoid(outputs) > 0.5).float()
                    correct += (preds == labels).sum().item()
                    total += labels.size(0)

                if total > 0:
                    running_loss = epoch_loss / total
                    running_acc = correct / total

                total_images += len(dataset)

                reporter.report(
                    bytes_downloaded=counter.total_bytes,
                    s3_requests=counter.total_requests,
                    images_processed=total_images,
                    loss=running_loss,
                    accuracy=running_acc,
                    status="training",
                )

            # Clean up chunk
            shutil.rmtree(CHUNK_DIR, ignore_errors=True)

        # Final report
        reporter.report(
            bytes_downloaded=counter.total_bytes,
            s3_requests=counter.total_requests,
            images_processed=total_images,
            loss=running_loss,
            accuracy=running_acc,
            status="complete",
        )
    finally:
        reporter.close()


if __name__ == "__main__":
    run()
