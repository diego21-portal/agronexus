"""Cloud settings and signed URL contracts without real cloud credentials."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

BACKEND = Path(__file__).resolve().parents[1]


def cloud_env(**overrides):
    return {
        **os.environ,
        "DJANGO_SETTINGS_MODULE": "config.settings.cloud",
        "SECRET_KEY": "test-only-not-a-production-secret",
        "ALLOWED_HOSTS": "api.example.invalid",
        "DATABASE_URL": "postgresql://test:test@localhost:5432/test",
        "CORS_ALLOWED_ORIGINS": "https://app.example.invalid",
        "CSRF_TRUSTED_ORIGINS": "https://app.example.invalid",
        "AWS_REGION": "us-east-1",
        "AWS_STORAGE_BUCKET_NAME": "agronexus-test",
        "AWS_S3_ENDPOINT_URL": "",
        "AWS_S3_ADDRESSING_STYLE": "path",
        "AWS_ACCESS_KEY_ID": "test-access",
        "AWS_SECRET_ACCESS_KEY": "test-secret",
        "AWS_SESSION_TOKEN": "",
        "AWS_EC2_METADATA_DISABLED": "true",
        "S3_ALLOW_INSECURE_LOCAL": "false",
        "S3_REQUEST_SSE": "true",
        **overrides,
    }


def run_cloud(script, **overrides):
    return subprocess.run([sys.executable, "-c", script], cwd=BACKEND,
                          env=cloud_env(**overrides), capture_output=True,
                          text=True, timeout=30, check=False)


@pytest.mark.parametrize("endpoint", ["", "https://objects.example.invalid"])
def test_cloud_settings_configuration(endpoint):
    result = run_cloud("""
from django.conf import settings
from django.core.files.storage import default_storage
from urllib.parse import parse_qs, urlsplit
options = settings.STORAGES['default']['OPTIONS']
assert options['default_acl'] is None
assert options['file_overwrite'] is False
assert options['querystring_auth'] is True
assert options['object_parameters']['ServerSideEncryption'] == 'AES256'
assert settings.DEBUG is False
assert settings.SECURE_SSL_REDIRECT is True
assert settings.SESSION_COOKIE_SECURE is True
assert settings.CSRF_COOKIE_SECURE is True
assert 'staticfiles' in settings.STORAGES
pdf = parse_qs(urlsplit(default_storage.url('products/documents/test.pdf')).query)
assert pdf['response-content-disposition'] == ['attachment']
assert pdf['X-Amz-Expires'] == ['300']
assert 'X-Amz-Signature' in pdf
image = parse_qs(urlsplit(default_storage.url('products/images/test.png')).query)
assert 'response-content-disposition' not in image
""", AWS_S3_ENDPOINT_URL=endpoint)
    assert result.returncode == 0, result.stderr


def test_reject_insecure_remote_endpoint():
    result = run_cloud("from django.conf import settings; print(settings.STORAGES)",
                       AWS_S3_ENDPOINT_URL="http://objects.example.invalid",
                       S3_ALLOW_INSECURE_LOCAL="true")
    assert result.returncode != 0
    assert "S3 requires HTTPS" in result.stderr
