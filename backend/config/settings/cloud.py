"""Portable production settings for S3-compatible object storage."""
from urllib.parse import urlsplit

from decouple import config
from django.core.exceptions import ImproperlyConfigured

from .production import *  # noqa: F403
from .production import STORAGES

AWS_REGION = config("AWS_REGION", default="us-east-1")
AWS_STORAGE_BUCKET_NAME = config("AWS_STORAGE_BUCKET_NAME")
AWS_S3_ENDPOINT_URL = config("AWS_S3_ENDPOINT_URL", default="") or None
AWS_S3_ADDRESSING_STYLE = config("AWS_S3_ADDRESSING_STYLE", default="auto")
if AWS_S3_ADDRESSING_STYLE not in {"auto", "path", "virtual"}:
    raise ImproperlyConfigured("Invalid S3 addressing style")
if AWS_S3_ENDPOINT_URL:
    endpoint = urlsplit(AWS_S3_ENDPOINT_URL)
    if (not endpoint.hostname or endpoint.username or endpoint.password
            or endpoint.query or endpoint.fragment or endpoint.path not in {"", "/"}):
        raise ImproperlyConfigured("Invalid S3 endpoint")
    if endpoint.scheme != "https" and not (
        endpoint.scheme == "http"
        and config("S3_ALLOW_INSECURE_LOCAL", default=False, cast=bool)
        and endpoint.hostname in {"localhost", "127.0.0.1", "::1", "minio"}
    ):
        raise ImproperlyConfigured("S3 requires HTTPS outside local testing")

STORAGES = {
    **STORAGES,
    "default": {
        "BACKEND": "apps.core.storage.PortableS3Storage",
        "OPTIONS": {
            "bucket_name": AWS_STORAGE_BUCKET_NAME,
            "region_name": AWS_REGION,
            "endpoint_url": AWS_S3_ENDPOINT_URL,
            "addressing_style": AWS_S3_ADDRESSING_STYLE,
            "location": "media",
            "default_acl": None,
            "file_overwrite": False,
            "querystring_auth": True,
            "querystring_expire": 300,
            "signature_version": "s3v4",
            "object_parameters": {"ServerSideEncryption": "AES256"} if config(
                "S3_REQUEST_SSE", default=True, cast=bool
            ) else {},
        },
    },
}
