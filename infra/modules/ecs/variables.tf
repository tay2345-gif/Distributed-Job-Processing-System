variable "subnets" {
  type = list(string)
}

variable "vpc_id" {
  type = string
}

variable "alb_security_group_id" {
  type        = string
  description = "ALB security group; ECS instances accept HTTP from this SG only."
}

variable "image" {
  type        = string
  description = "Container image URI for the worker (e.g. ECR repository URL:tag)."
}

variable "sqs_url" {
  type = string
}

variable "table_name" {
  type = string
}

variable "task_role_arn" {
  type        = string
  description = "IAM role assumed by the task (SQS/DynamoDB access)."
}

variable "target_group_arn" {
  type        = string
  description = "ALB target group for the HTTP API service."
}
