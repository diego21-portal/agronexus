# ADR 0004: AWS Cloud Deployment

## Status

Accepted

## Context

AgroNexus is a modular marketplace application built
with Django REST Framework, React and PostgreSQL.

Version 1.2.0 established containerized deployment,
automated testing and security auditing.

Version 1.3.0 introduces an AWS deployment architecture.

## Decision

Use AWS managed services:

- ECS Fargate for backend containers.
- ECR for container image storage.
- RDS for PostgreSQL persistence.
- S3 for frontend assets and uploaded media.
- CloudFront for frontend distribution.
- Application Load Balancer for API traffic.
- ACM and Route 53 for HTTPS and DNS.
- Secrets Manager for application secrets.
- CloudWatch for operational logging.
- GitHub Actions with OIDC for deployment.

Retain the modular monolith architecture.

## Security

- No permanent AWS credentials in GitHub.
- Least-privilege IAM policies.
- Private database access.
- Encrypted data in transit and at rest.
- Separate staging and production environments.
- Public production deployment requires security approval.

## Consequences

Benefits:

- Managed infrastructure.
- Independent application deployments.
- Persistent storage.
- Mobile-ready API architecture.
- Improved operational visibility.

Trade-offs:

- Cloud infrastructure costs.
- Additional operational complexity.
- AWS service dependencies.
- Network and IAM configuration requirements.

## Alternatives considered

- Single EC2 instance.
- Kubernetes and Amazon EKS.
- Platform-as-a-Service deployment.

These alternatives are deferred to avoid unnecessary
infrastructure complexity.
