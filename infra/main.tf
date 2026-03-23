module "vpc" {
  source = "./modules/vpc"
}

module "alb" {
  source  = "./modules/alb"
  subnets = module.vpc.public_subnets
  vpc_id  = module.vpc.vpc_id
}

module "services" {
  source = "./modules/services"
}

module "ecs" {
  source                = "./modules/ecs"
  subnets               = module.vpc.public_subnets
  vpc_id                = module.vpc.vpc_id
  alb_security_group_id = module.alb.security_group_id
  image                 = var.worker_image
  sqs_url               = module.services.sqs_url
  table_name            = module.services.dynamodb_table
  task_role_arn         = module.services.task_role_arn
  target_group_arn      = module.alb.target_group_arn
}
