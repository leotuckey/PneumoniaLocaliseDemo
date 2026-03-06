#!/bin/bash
set -e

RUNNER=${RUNNER:-baseline}
echo "Starting runner: $RUNNER"

python -m training.src.runner_${RUNNER}
