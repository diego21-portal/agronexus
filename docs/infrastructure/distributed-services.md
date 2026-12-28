# Distributed Services

## AgroNexus v1.4.0

AgroNexus uses optional Redis-backed distributed caching
and Celery for asynchronous processing.

## Components

- Django REST Framework
- Redis
- Celery Worker
- Celery Beat
- PostgreSQL as the source of truth

## Environment variables

- REDIS_URL
- CELERY_BROKER_URL
- CELERY_RESULT_BACKEND
- CELERY_TASK_ALWAYS_EAGER

## Local infrastructure

Start Redis with:

    docker compose -f ops/compose.infrastructure.yml up -d --wait

The local Redis service is bound to loopback only.

## Reliability

Infrastructure tasks are isolated from commercial operations.
Commercial tasks must be designed for idempotency and retries.

Redis is not the authoritative store for orders, inventory,
payments or customer records.

Production deployments require authentication, network
isolation, appropriate persistence and monitoring.

Shared caching does not guarantee atomic authentication
rate limiting. Horizontal scaling requires further validation.

Only one Celery Beat scheduler should be active.
