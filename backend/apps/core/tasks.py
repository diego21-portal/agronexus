"""Infrastructure tasks without commercial side effects."""

from datetime import datetime, timezone

from celery import shared_task
from django.core.cache import cache


@shared_task(name="agronexus.infrastructure.ping")
def infrastructure_ping():
    return {
        "service": "agronexus",
        "status": "ok",
    }


@shared_task(
    name="agronexus.infrastructure.heartbeat",
    ignore_result=True,
)
def infrastructure_heartbeat():
    cache.set(
        "infrastructure:worker:heartbeat",
        datetime.now(timezone.utc).isoformat(),
        timeout=180,
    )
