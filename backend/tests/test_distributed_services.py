from django.core.cache import cache

from apps.core.tasks import (
    infrastructure_heartbeat,
    infrastructure_ping,
)


def test_infrastructure_ping():
    result = infrastructure_ping.run()

    assert result == {
        "service": "agronexus",
        "status": "ok",
    }


def test_infrastructure_heartbeat():
    key = "infrastructure:worker:heartbeat"

    cache.delete(key)

    try:
        infrastructure_heartbeat.run()

        assert cache.get(key) is not None
    finally:
        cache.delete(key)


def test_cache_roundtrip():
    key = "infrastructure:test:roundtrip"

    try:
        cache.set(key, "OK", timeout=30)

        assert cache.get(key) == "OK"
    finally:
        cache.delete(key)
