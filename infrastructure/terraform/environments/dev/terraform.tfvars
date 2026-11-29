aws_region = "ap-south-1"

vpc_cidr = "10.0.0.0/16"

public_subnet_cidrs = [
  "10.0.0.0/24",
  "10.0.1.0/24"
]

private_subnet_cidrs = [
  "10.0.10.0/24",
  "10.0.11.0/24"
]
kubernetes_version = "1.36"

cluster_endpoint_public_access_cidrs = [
  "117.252.119.183/32"
]
