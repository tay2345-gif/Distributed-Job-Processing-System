provider "aws" {
  region = "us-east-1"
}

terraform {
  required_version = ">= 1.10.0"

  backend "s3" {
    bucket       = "tashuan-terraform-state-bucket"
    key          = "ecs-project/terraform.tfstate"
    region       = "us-east-1"
    use_lockfile = true
  }
}
