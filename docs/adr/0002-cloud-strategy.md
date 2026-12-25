# ADR-0002: Cloud Deployment Strategy

## Status

Proposed.

## Context

AgroNexus requires a publicly accessible deployment
with secure networking, persistent storage and
automated delivery.

## Proposed decision

Use AWS as the target cloud provider.

Candidate services:

- ECS Fargate for application containers.
- ECR for container images.
- RDS for PostgreSQL.
- S3 for object storage.
- CloudFront for frontend delivery.
- ACM for TLS certificates.
- IAM and Secrets Manager for access and secrets.
- CloudWatch for operational monitoring.
- Terraform for infrastructure management.

## Constraints

- Infrastructure costs must be evaluated.
- Production credentials must remain outside Git.
- Database access must be restricted.
- Deployments must support rollback.
- Infrastructure must be reproducible.

## Implementation

Planned for v1.3.0 and v1.4.0.

No AWS resources are provisioned by this decision.
