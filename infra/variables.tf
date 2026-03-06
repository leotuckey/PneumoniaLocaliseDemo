variable "region" {
  default = "us-east-1"
}

variable "bucket_name" {
  default = "pneumonia-demo-bucket"
}

variable "project_name" {
  default = "pneumonia-demo"
}

variable "training_instance_type" {
  default = "g4dn.xlarge"
}

variable "api_instance_type" {
  default = "t3.small"
}
