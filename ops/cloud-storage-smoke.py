"""Exercise real S3 protocol against a disposable local object store."""
import os
from urllib.request import urlopen

import boto3
from botocore.config import Config
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage

client = boto3.client("s3", endpoint_url=os.environ["AWS_S3_ENDPOINT_URL"],
                      region_name=os.environ["AWS_REGION"],
                      config=Config(s3={"addressing_style": "path"}))
client.create_bucket(Bucket=os.environ["AWS_STORAGE_BUCKET_NAME"])
for path, payload in [("products/images/smoke.png", b"image-storage-smoke"),
                      ("products/documents/smoke.pdf", b"%PDF-1.4\nsmoke")]:
    name = default_storage.save(path, ContentFile(payload))
    try:
        assert default_storage.exists(name)
        with default_storage.open(name) as file:
            assert file.read() == payload
        with urlopen(default_storage.url(name), timeout=10) as response:
            assert response.read() == payload
            if path.endswith(".pdf"):
                assert response.headers["Content-Disposition"] == "attachment"
        second = default_storage.save(path, ContentFile(payload))
        try:
            assert second != name
        finally:
            default_storage.delete(second)
    finally:
        default_storage.delete(name)
    assert not default_storage.exists(name)
print("S3 storage smoke passed: save, read, signed GET, attachment, collision, delete")
