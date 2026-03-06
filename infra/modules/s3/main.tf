variable "bucket_name" {}

resource "aws_s3_bucket" "data" {
  bucket        = var.bucket_name
  force_destroy = true
  tags          = { Name = var.bucket_name }
}

resource "aws_s3_bucket_public_access_block" "data" {
  bucket                  = aws_s3_bucket.data.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

output "bucket_arn"  { value = aws_s3_bucket.data.arn }
output "bucket_name" { value = aws_s3_bucket.data.bucket }
