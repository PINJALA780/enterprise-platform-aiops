resource "aws_security_group" "endpoints" {
  name        = "${var.project_name}-${var.environment}-vpce-sg"
  description = "Allow HTTPS from private workloads to VPC endpoints"
  vpc_id      = var.vpc_id


  tags = {
    Name = "${var.project_name}-${var.environment}-vpce-sg"
    Tier = "private"
  }
}

resource "aws_vpc_security_group_ingress_rule" "https_from_application" {
  security_group_id            = aws_security_group.endpoints.id
  referenced_security_group_id = var.application_security_group_id
  description                  = "Allow HTTPS from application workloads"

  ip_protocol = "tcp"
  from_port   = 443
  to_port     = 443
}

resource "aws_vpc_endpoint" "interface" {
  for_each = toset(var.interface_services)

  vpc_id              = var.vpc_id
  service_name        = "com.amazonaws.${var.aws_region}.${each.value}"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = var.private_subnet_ids
  security_group_ids  = [aws_security_group.endpoints.id]
  private_dns_enabled = true

  tags = {
    Name = "${var.project_name}-${var.environment}-${each.value}"
  }
}

resource "aws_vpc_endpoint" "s3" {
  vpc_id            = var.vpc_id
  service_name      = "com.amazonaws.${var.aws_region}.s3"
  vpc_endpoint_type = "Gateway"
  route_table_ids   = var.private_route_table_ids

  tags = {
    Name = "${var.project_name}-${var.environment}-s3-endpoint"
  }
}

resource "aws_vpc_security_group_ingress_rule" "https_from_eks_cluster" {
  security_group_id            = aws_security_group.endpoints.id
  referenced_security_group_id = var.cluster_security_group_id
  description                  = "Allow HTTPS from EKS cluster and worker nodes"

  ip_protocol = "tcp"
  from_port   = 443
  to_port     = 443
}
