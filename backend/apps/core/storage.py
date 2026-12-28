"""Preserve attachment downloads when media is served directly by S3."""
from storages.backends.s3 import S3Storage


class PortableS3Storage(S3Storage):
    def url(self, name, parameters=None, expire=None, http_method=None):
        params = dict(parameters or {})
        if name.startswith("products/documents/"):
            params["ResponseContentDisposition"] = "attachment"
            params["ResponseContentType"] = "application/octet-stream"
        return super().url(name, parameters=params, expire=expire, http_method=http_method)
