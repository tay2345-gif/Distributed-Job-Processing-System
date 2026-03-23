variable "worker_image" {
  type        = string
  description = "Docker image for the SQS worker (build/push to ECR and set this URI)."
}
