output "sqs_url" {
  value = aws_sqs_queue.tasks.url
}

output "dynamodb_table" {
  value = aws_dynamodb_table.tasks.name
}

output "task_role_arn" {
  value = aws_iam_role.ecs_task_role.arn
}

