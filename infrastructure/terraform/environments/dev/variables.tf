variable "aws_region" {
  description = "AWS region for the development environment"
  type        = string
}

variable "project_name" {
  description = "Name of the enterprise platform"
  type        = string
  default     = "enterprise-platform-aiops"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}

variable "vpc_cidr" {
  description = "CIDR range for the development VPC"
  type        = string
}

variable "public_subnet_cidrs" {
  description = "Public subnet CIDR ranges"
  type        = list(string)
}

variable "private_subnet_cidrs" {
  description = "Private subnet CIDR ranges"
  type        = list(string)
}
variable "kubernetes_version" {
  type = string
}

variable "cluster_endpoint_public_access_cidrs" {
  type = list(string)
}
