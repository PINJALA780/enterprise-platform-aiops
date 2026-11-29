module "network" {
  source = "../../modules/network"

  project_name         = var.project_name
  environment          = var.environment
  vpc_cidr             = var.vpc_cidr
  public_subnet_cidrs  = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
}

module "security" {
  source = "../../modules/security"

  vpc_id           = module.network.vpc_id
  project_name     = var.project_name
  environment      = var.environment
  application_port = 8000
}

module "nat" {
  source = "../../modules/nat"

  project_name            = var.project_name
  environment             = var.environment
  public_subnet_id        = module.network.public_subnet_ids[0]
  private_route_table_ids = module.network.private_route_table_ids

  depends_on = [module.network]
}
module "vpc_endpoints" {
  source = "../../modules/vpc-endpoints"

  project_name                  = var.project_name
  environment                   = var.environment
  aws_region                    = var.aws_region
  vpc_id                        = module.network.vpc_id
  private_subnet_ids            = module.network.private_subnet_ids
  private_route_table_ids       = module.network.private_route_table_ids
  application_security_group_id = module.security.application_security_group_id
  cluster_security_group_id     = module.eks.cluster_security_group_id

  depends_on = [module.network, module.security]
}
module "iam" {
  source = "../../modules/iam"

  project_name = var.project_name
  environment  = var.environment
}

module "eks" {
  source = "../../modules/eks"

  project_name     = var.project_name
  environment      = var.environment
  cluster_role_arn = module.iam.eks_cluster_role_arn

  private_subnet_ids = module.network.private_subnet_ids

  kubernetes_version = var.kubernetes_version

  cluster_endpoint_public_access_cidrs = var.cluster_endpoint_public_access_cidrs

  depends_on    = [module.iam]
  node_role_arn = module.iam.eks_node_role_arn
}
