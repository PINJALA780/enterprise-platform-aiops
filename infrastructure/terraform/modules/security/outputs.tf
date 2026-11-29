output "alb_security_group_id" {
  description = "Security group ID for the public application load balancer"
  value       = aws_security_group.alb.id
}

output "application_security_group_id" {
  description = "Security group ID for private application workloads"
  value       = aws_security_group.application.id
}
