#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
root=$PWD
name="agronexus-s3-smoke-$$"
credentials=$(mktemp)

export AWS_ACCESS_KEY_ID="smoke-$(openssl rand -hex 8)"
export AWS_SECRET_ACCESS_KEY="$(openssl rand -hex 24)"

unset AWS_SESSION_TOKEN AWS_SECURITY_TOKEN AWS_PROFILE

export AWS_EC2_METADATA_DISABLED=true
export AWS_REGION=us-east-1
export AWS_STORAGE_BUCKET_NAME=agronexus-smoke
export AWS_S3_ADDRESSING_STYLE=path
export S3_ALLOW_INSECURE_LOCAL=true
export S3_REQUEST_SSE=false
export DJANGO_SETTINGS_MODULE=config.settings.cloud
export SECRET_KEY="$(openssl rand -hex 32)"
export ALLOWED_HOSTS=localhost
export DATABASE_URL=postgresql://test:test@localhost:5432/test
export CORS_ALLOWED_ORIGINS=https://localhost
export CSRF_TRUSTED_ORIGINS=https://localhost

cleanup() {
    docker rm -f "$name" >/dev/null 2>&1 || true
    rm -f "$credentials"
}

trap cleanup EXIT

python - "$credentials" <<'PY'
import json
import os
import sys

with open(sys.argv[1], "w") as f:
    json.dump({
        "identities": [{
            "name": "agronexus-smoke",
            "credentials": [{
                "accessKey": os.environ["AWS_ACCESS_KEY_ID"],
                "secretKey": os.environ["AWS_SECRET_ACCESS_KEY"]
            }],
            "actions": ["Admin", "Read", "Write", "List", "Tagging"]
        }]
    }, f)
PY

chmod 644 "$credentials"

docker run -d \
    --name "$name" \
    -p 127.0.0.1::8333 \
    -v "$credentials:/etc/seaweedfs/s3.json:ro" \
    "${S3_TEST_IMAGE:-chrislusf/seaweedfs:3.85}" \
    server -dir=/data -s3 \
    -s3.port=8333 \
    -s3.config=/etc/seaweedfs/s3.json \
    >/dev/null

export AWS_S3_ENDPOINT_URL="http://$(docker port "$name" 8333/tcp | head -1)"

python - <<'PY'
import os
import time

import boto3
from botocore.config import Config

client = boto3.client(
    "s3",
    endpoint_url=os.environ["AWS_S3_ENDPOINT_URL"],
    config=Config(
        connect_timeout=2,
        read_timeout=2,
        retries={"max_attempts": 0},
        s3={"addressing_style": "path"},
    ),
)

for attempt in range(45):
    try:
        client.list_buckets()
        print("S3 server ready")
        break
    except Exception:
        if attempt == 44:
            raise
        time.sleep(2)
PY

cd backend

PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}" \
    python "$root/ops/cloud-storage-smoke.py"
