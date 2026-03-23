output "cluster_name" {
  value = aws_ecs_cluster.this.name
}

output "cloudwatch_log_group_name" {
  value       = aws_cloudwatch_log_group.ecs.name
  description = "Container stdout/stderr (api / worker stream prefixes)."
}