#!/bin/bash
set -e

echo "=== Tearing down Pneumonia Demo ==="
cd infra
terraform destroy -auto-approve
echo "=== Teardown complete ==="
