terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

module "networking" {
  source       = "./modules/networking"
  project_name = var.project_name
}

module "s3" {
  source      = "./modules/s3"
  bucket_name = var.bucket_name
}

module "iam" {
  source       = "./modules/iam"
  project_name = var.project_name
  bucket_arn   = module.s3.bucket_arn
}

module "ec2_training" {
  source            = "./modules/ec2-training"
  project_name      = var.project_name
  instance_type     = var.training_instance_type
  subnet_id         = module.networking.public_subnet_id
  security_group_id = module.networking.training_sg_id
  instance_profile  = module.iam.training_instance_profile
}

module "ec2_api" {
  source            = "./modules/ec2-api"
  project_name      = var.project_name
  instance_type     = var.api_instance_type
  subnet_id         = module.networking.public_subnet_id
  security_group_id = module.networking.api_sg_id
  instance_profile  = module.iam.api_instance_profile
}
