# AgroNexus AWS Infrastructure

Target release: v1.3.0

## Architecture

- Frontend: S3 and CloudFront.
- Backend: ECS Fargate and ECR.
- Database: RDS PostgreSQL.
- Networking: VPC and Application Load Balancer.
- Security: IAM, ACM and Secrets Manager.
- Monitoring: CloudWatch.
- Deployment: GitHub Actions and OIDC.

## Environments

### Staging

Integration testing and deployment validation.

### Production

Public deployment with explicit approval,
security validation and backup procedures.

## Deployment requirements

- AWS account.
- AWS CLI v2.
- Authorized AWS identity.
- Configured billing alerts.
- Docker.
- GitHub Actions.

## Security requirements

Never commit credentials, access tokens,
database passwords or application secrets.

## Release strategy

1. Validate application.
2. Build immutable container image.
3. Push image to ECR.
4. Execute database migrations.
5. Deploy ECS task definition.
6. Validate health checks.
7. Publish frontend assets.
8. Execute smoke tests.
9. Roll back on deployment failure.

## Current status

Architecture planned.
AWS resources not yet provisioned.

## v1.3.0 scope update

AWS is an optional target. See [portable deployment](../../docs/cloud/portable-deployment.md). No AWS resources have been provisioned by this release.
