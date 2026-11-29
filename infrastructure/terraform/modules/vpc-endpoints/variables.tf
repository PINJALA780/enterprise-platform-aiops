variable "project_name" {
  description = "Project name"
  type        = string
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "aws_region" {
  description = "AWS region for VPC endpoints"
  type        = string
}

variable "vpc_id" {
  description = "VPC ID for endpoint deployment"
  type        = string
}

variable "private_subnet_ids" {
  description = "Private subnet IDs for interface endpoints"
  type        = list(string)
}

variable "private_route_table_ids" {
  description = "Private route table IDs for the S3 gateway endpoint"
  type        = list(string)
}

variable "application_security_group_id" {
  description = "Application security group allowed to access endpoints"
  type        = string
}

variable "interface_services" {
  description = "AWS interface endpoint services"
  type        = list(string)

  default = [
    "ecr.api",
    "ecr.dkr",
    "logs",
    "sts"
  ]
}

variable "cluster_security_group_id" {
  description = "EKS cluster security group allowed to access VPC endpoints"
  type        = string
}
