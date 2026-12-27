"""Validate cloud configuration without accessing AWS."""

import os
import subprocess
import sys
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[1]


def test_cloud_settings_configuration():
    env = {
        **os.environ,
        "DJANGO_SETTINGS_MODULE": "config.settings.cloud",
        "SECRET_KEY": "cloud-test-only-not-a-real-secret",
        "ALLOWED_HOSTS": "api.example.com",
        "DATABASE_URL": (
            "postgresql://test:test@localhost:5432/test"
        ),
        "CORS_ALLOWED_ORIGINS": "https://app.example.com",
        "CSRF_TRUSTED_ORIGINS": "https://app.example.com",
        "AWS_REGION": "us-east-1",
        "AWS_STORAGE_BUCKET_NAME": "agronexus-test-bucket",
        "AWS_EC2_METADATA_DISABLED": "true",
    }

    script = """
from django.conf import settings

storage = settings.STORAGES["default"]
options = storage["OPTIONS"]

assert storage["BACKEND"] == "storages.backends.s3.S3Storage"
assert options["bucket_name"] == "agronexus-test-bucket"
assert options["default_acl"] is None
assert options["file_overwrite"] is False
assert options["querystring_auth"] is True
assert options["querystring_expire"] == 300
assert options["object_parameters"]["ServerSideEncryption"] == "AES256"

assert settings.DEBUG is False
assert settings.SECURE_SSL_REDIRECT is True
assert settings.SESSION_COOKIE_SECURE is True
assert settings.CSRF_COOKIE_SECURE is True

assert "staticfiles" in settings.STORAGES
"""

    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=BACKEND_DIR,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    assert result.returncode == 0, result.stderr
