variable "project_name" {
  description = "Project name"
  type        = string
}

variable "environment" {
  description = "Environment name"
  type        = string
}

variable "public_subnet_id" {
  description = "Public subnet ID where NAT Gateway will be deployed"
  type        = string
}
variable "private_route_table_ids" {
  description = "Private route table IDs that use the NAT Gateway"
  type        = list(string)
}
