"""AWS cloud settings for AgroNexus."""

from .production import *  # noqa: F403
from .production import STORAGES

from decouple import config


# =========================================================
# AWS
# =========================================================

AWS_REGION = config(
    "AWS_REGION",
    default="us-east-1",
)

AWS_STORAGE_BUCKET_NAME = config(
    "AWS_STORAGE_BUCKET_NAME",
)


# =========================================================
# OBJECT STORAGE
# =========================================================

STORAGES = {
    **STORAGES,
    "default": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "bucket_name": AWS_STORAGE_BUCKET_NAME,
            "region_name": AWS_REGION,
            "location": "media",
            "default_acl": None,
            "file_overwrite": False,
            "querystring_auth": True,
            "querystring_expire": 300,
            "signature_version": "s3v4",
            "object_parameters": {
                "ServerSideEncryption": "AES256",
            },
        },
    },
}


# =========================================================
# CLOUD HEALTH CHECKS
# =========================================================

SECURE_REDIRECT_EXEMPT = [
    r"^health/$",
    r"^ready/$",
]
