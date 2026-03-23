output "alb_dns_name" {
  value       = module.alb.alb_dns
  description = "Open this URL in a browser for the web UI."
}

output "ecs_cloudwatch_log_group" {
  value       = module.ecs.cloudwatch_log_group_name
  description = "CloudWatch Logs for API and worker containers."
}
