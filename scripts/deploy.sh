#!/bin/bash
set -e

echo "=== Deploying Pneumonia Demo ==="

# Apply Terraform
cd infra
terraform init
terraform apply -auto-approve

# Get outputs
API_IP=$(terraform output -raw api_public_ip)
TRAINING_ID=$(terraform output -raw training_instance_id)

echo "API IP: $API_IP"
echo "Training Instance: $TRAINING_ID"

cd ..

echo "=== Deploy complete ==="
echo "Dashboard: http://$API_IP:3000"
echo "API: http://$API_IP:8000"
