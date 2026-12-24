#!/usr/bin/env bash
# Disposable CI runner only. Real images, temporary SQLite, private test CA.
set -euo pipefail
test_dir=$(mktemp -d)
cleanup() {
  docker logs agronexus-ci-web 2>&1 || true
  docker logs agronexus-ci-proxy 2>&1 || true
  docker rm -f agronexus-ci-proxy agronexus-ci-web >/dev/null 2>&1 || true
  docker volume rm agronexus-ci-static agronexus-ci-media >/dev/null 2>&1 || true
  docker network rm agronexus-ci >/dev/null 2>&1 || true
  rm -rf "$test_dir"
}
trap cleanup EXIT

start_web() {
  docker run -d --name agronexus-ci-web --network agronexus-ci --network-alias web \
    -e DJANGO_SETTINGS_MODULE=config.settings.local \
    -e ALLOWED_HOSTS=app.test,api.test,127.0.0.1 \
    -e DB_ENGINE=django.db.backends.sqlite3 -e DB_NAME=/tmp/smoke.sqlite3 \
    -v agronexus-ci-static:/app/staticfiles -v agronexus-ci-media:/app/media \
    agronexus-backend:ci sh -c 'python manage.py migrate --noinput && python manage.py collectstatic --noinput && exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 1' >/dev/null
  for attempt in {1..60}; do
    if docker exec agronexus-ci-web python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/', timeout=2)" >/dev/null 2>&1; then return; fi
    sleep 1
  done
  return 1
}
start_proxy() {
  docker run -d --name agronexus-ci-proxy --network agronexus-ci \
    -e APP_DOMAIN=app.test -e API_DOMAIN=api.test -e HTTPS_PORT=18443 \
    -p 127.0.0.1:18080:80 -p 127.0.0.1:18443:443 \
    -v "$test_dir/tls:/etc/nginx/tls:ro" \
    -v agronexus-ci-static:/srv/staticfiles:ro -v agronexus-ci-media:/srv/media:ro \
    agronexus-frontend:ci >/dev/null
  for attempt in {1..60}; do
    if curl --silent --fail --connect-timeout 2 --max-time 5 --cacert "$test_dir/tls/fullchain.pem" https://app.test:18443/api/v1/products/ >/dev/null; then return; fi
    sleep 1
  done
  return 1
}
verify_media() {
  for origin in https://app.test:18443 https://api.test:18443; do
    curl --silent --show-error --fail --max-time 10 --cacert "$test_dir/tls/fullchain.pem" \
      -D "$test_dir/document.headers" "$origin/media/products/documents/ci-smoke.pdf" -o "$test_dir/received.pdf"
    grep -qi '^content-disposition: attachment' "$test_dir/document.headers"
    grep -qi '^x-content-type-options: nosniff' "$test_dir/document.headers"
    cmp "$test_dir/expected.pdf" "$test_dir/received.pdf"
    curl --silent --show-error --fail --max-time 10 --cacert "$test_dir/tls/fullchain.pem" \
      "$origin/media/products/images/ci-smoke.png" -o "$test_dir/received.png"
    cmp "$test_dir/expected.png" "$test_dir/received.png"
  done
}

docker run --rm \
  -e SECRET_KEY=agronexus-ci-only-secret-key-for-settings-validation-2026 \
  -e ALLOWED_HOSTS=app.test,api.test \
  -e DATABASE_URL=postgresql://ci:ci@database.invalid/ci \
  -e CORS_ALLOWED_ORIGINS=https://app.test \
  -e CSRF_TRUSTED_ORIGINS=https://app.test,https://api.test \
  agronexus-backend:ci python manage.py check --deploy --tag security

docker network create agronexus-ci >/dev/null
docker volume create agronexus-ci-static >/dev/null
docker volume create agronexus-ci-media >/dev/null
mkdir "$test_dir/tls"
openssl req -x509 -newkey rsa:2048 -nodes -days 1 \
  -keyout "$test_dir/tls/privkey.pem" -out "$test_dir/tls/fullchain.pem" \
  -subj /CN=app.test -addext subjectAltName=DNS:app.test,DNS:api.test 2>/dev/null
# Allow the non-root Nginx container to read the disposable TLS key.
sudo chgrp 101 "$test_dir/tls/privkey.pem"
sudo chmod 640 "$test_dir/tls/privkey.pem"
chmod 755 "$test_dir/tls"

# These reserved names are installed only in GitHub's disposable runner.
printf '127.0.0.1 app.test api.test\n' | sudo tee -a /etc/hosts >/dev/null
export NO_PROXY="${NO_PROXY:+$NO_PROXY,}app.test,api.test"

start_web
docker exec -i agronexus-ci-web python - <<'PY'
from pathlib import Path
from PIL import Image
root = Path('/app/media/products')
(root / 'documents').mkdir(parents=True, exist_ok=True)
(root / 'images').mkdir(parents=True, exist_ok=True)
(root / 'documents/ci-smoke.pdf').write_bytes(b'%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\ntrailer\n<< /Root 1 0 R >>\n%%EOF\n')
Image.new('RGB', (2, 2), 'green').save(root / 'images/ci-smoke.png', 'PNG')
PY
docker cp agronexus-ci-web:/app/media/products/documents/ci-smoke.pdf "$test_dir/expected.pdf"
docker cp agronexus-ci-web:/app/media/products/images/ci-smoke.png "$test_dir/expected.png"
start_proxy
docker exec agronexus-ci-proxy nginx -t
redirect=$(curl --silent --max-time 10 -o /dev/null -w '%{redirect_url}' http://app.test:18080/account/orders)
[[ "$redirect" == https://app.test:18443/account/orders ]]
APP_ORIGIN=https://app.test:18443 API_ORIGIN=https://api.test:18443 \
  CA_CERT="$test_dir/tls/fullchain.pem" bash ops/smoke.sh
verify_media

# Recreate both containers, preserving only the named volumes. SQLite is rebuilt.
docker rm -f agronexus-ci-proxy agronexus-ci-web >/dev/null
start_web
start_proxy
APP_ORIGIN=https://app.test:18443 API_ORIGIN=https://api.test:18443 \
  CA_CERT="$test_dir/tls/fullchain.pem" bash ops/smoke.sh
verify_media
echo 'Media persistence passed after container recreation; PDFs download as attachments.'
