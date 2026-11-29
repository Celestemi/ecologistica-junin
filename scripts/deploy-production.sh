#!/usr/bin/env bash
set -euo pipefail
cd /opt/ecologistica
test -s .env.production
test -s release.tar.gz
release="releases/$(date -u +%Y%m%d%H%M%S)"
mkdir -p "$release" backups
tar -xzf release.tar.gz -C "$release"
chmod 700 backups
if docker compose --env-file .env.production -f "$release/docker-compose.production.yml" ps --status running --services | grep -qx db; then
  docker compose --env-file .env.production -f "$release/docker-compose.production.yml" exec -T db sh -c 'pg_dump -U "$POSTGRES_USER" "$POSTGRES_DB"' > "backups/$(date -u +%Y%m%d%H%M%S).sql"
fi
docker compose --env-file .env.production -f "$release/docker-compose.production.yml" up -d --build --wait --wait-timeout 180
docker compose --env-file .env.production -f "$release/docker-compose.production.yml" exec -T backend python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/db')"
