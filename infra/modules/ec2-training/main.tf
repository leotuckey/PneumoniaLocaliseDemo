variable "project_name" {}
variable "instance_type" {}
variable "subnet_id" {}
variable "security_group_id" {}
variable "instance_profile" {}

data "aws_ami" "deep_learning" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["Deep Learning AMI GPU PyTorch * (Ubuntu 22.04) *"]
  }
}

resource "aws_spot_instance_request" "training" {
  ami                    = data.aws_ami.deep_learning.id
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = [var.security_group_id]
  iam_instance_profile   = var.instance_profile
  wait_for_fulfillment   = true
  spot_type              = "one-time"

  root_block_device {
    volume_size = 100
    volume_type = "gp3"
  }

  user_data = <<-EOF
    #!/bin/bash
    apt-get update -y
    apt-get install -y docker.io
    systemctl enable docker
    systemctl start docker
  EOF

  tags = { Name = "${var.project_name}-training" }
}

output "instance_id" { value = aws_spot_instance_request.training.spot_instance_id }
