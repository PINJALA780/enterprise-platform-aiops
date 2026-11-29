output "vpc_id" {
  description = "Development VPC ID"
  value       = module.network.vpc_id
}

output "public_subnet_ids" {
  description = "Public subnet IDs"
  value       = module.network.public_subnet_ids
}

output "private_subnet_ids" {
  description = "Private subnet IDs"
  value       = module.network.private_subnet_ids
}

output "alb_security_group_id" {
  description = "ALB security group ID"
  value       = module.security.alb_security_group_id
}

output "application_security_group_id" {
  description = "Application security group ID"
  value       = module.security.application_security_group_id
}
output "nat_gateway_id" {
  description = "Development NAT Gateway ID"
  value       = module.nat.nat_gateway_id
}

output "nat_public_ip" {
  description = "Development NAT Gateway public IP"
  value       = module.nat.nat_public_ip
}
output "endpoint_security_group_id" {
  description = "VPC endpoint security group ID"
  value       = module.vpc_endpoints.endpoint_security_group_id
}

output "interface_endpoint_ids" {
  description = "Interface VPC endpoint IDs"
  value       = module.vpc_endpoints.interface_endpoint_ids
}

output "s3_gateway_endpoint_id" {
  description = "S3 gateway endpoint ID"
  value       = module.vpc_endpoints.s3_gateway_endpoint_id
}
output "eks_cluster_role_arn" {
  value = module.iam.eks_cluster_role_arn
}

output "eks_node_role_arn" {
  value = module.iam.eks_node_role_arn
}
