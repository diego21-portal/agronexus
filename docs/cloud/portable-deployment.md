# Portable deployment — v1.3.0

The existing Docker production stack remains the supported baseline. Cloud settings are an opt-in profile for S3-compatible object storage, not a deployed cloud environment.

## Local verification

From the repository root, with the backend Python 3.12 environment active:

```sh
bash ops/cloud-storage-smoke.sh
```

This creates a disposable SeaweedFS container bound to loopback, uses randomly generated test credentials, and removes the container on exit. The pinned image is for local testing only. It is not a production image recommendation. The test exercises object bytes, not image/PDF format validation (covered by the existing application tests).

## Hosting contract

- Run the existing non-root backend and frontend images; terminate HTTPS at a trusted reverse proxy. Do not expose Gunicorn directly. Strip untrusted forwarded headers at the proxy. Keep the current single-worker/single-replica limit until shared throttling is implemented.
- Use PostgreSQL with TLS; configure `DATABASE_URL`, allowed hosts, CORS, CSRF and a unique secret. Run migrations and collectstatic explicitly before switching traffic.
- For S3-compatible media, select `config.settings.cloud` and inject the variables in `infra/aws/environments/staging/env.example`. Use a private bucket and least-privilege credentials. Never commit credentials. For AWS prefer workload IAM; OCI S3 compatibility requires provider-specific credentials, endpoint and addressing style. For other clouds use an S3-compatible service or implement a separate storage adapter.
- Set `S3_REQUEST_SSE=false` only if the provider enforces encryption at rest separately and does not support the request header. Local smoke disables this header because it does not configure a KMS. Never use the local insecure endpoint option publicly.
- The endpoint must be reachable by both backend and browser. Signed URLs expire after five minutes; clients must refresh the API response if expired. PDF URLs include an attachment response override. Do not cache signed URLs beyond their validity. Existing local media must be migrated separately before switching storage backends.
- Keep health checks behind a trusted proxy with the configured Host and HTTPS indication. Direct ALB health-check integration is not implemented. Use `/health/` for liveness and `/ready/` for database readiness.
- Provider-specific IAM, network, DNS, TLS, billing, backups, deployment automation and rollback must be verified before a public release. The Pillow exception in `docs/security/dependency-exceptions.md` is not production approval.

## Provider mapping (not provisioned)

| Capability | AWS | OCI | Generic VPS |
|---|---|---|---|
| Containers | ECS | Compute / Container Instances | Docker |
| Database | RDS PostgreSQL | OCI PostgreSQL | PostgreSQL with TLS |
| Object storage | S3 | Object Storage S3 API | S3-compatible service |
| HTTPS | ALB / CloudFront | Load Balancer | Nginx / Caddy |

Terraform, provider-specific provisioning and CD are deferred. This release validates portable application configuration and local object storage, not production infrastructure.
