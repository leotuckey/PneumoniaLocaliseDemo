output "api_public_ip" {
  value = module.ec2_api.public_ip
}

output "training_instance_id" {
  value = module.ec2_training.instance_id
}

output "s3_bucket" {
  value = module.s3.bucket_name
}
