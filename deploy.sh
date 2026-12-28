#!/bin/sh
# deploy.sh — run on VPS after pulling code.
# Pulls the new image, restarts the web service, waits until it is healthy
# and purges Cloudflare cache for JS files (avoids stale vimNav.js).
set -e

# Load Cloudflare credentials from optional .env.prod file
[ -f .env.prod ] && . ./.env.prod

echo "==> Pulling new image from GHCR..."
docker compose pull web

# entrypoint.sh runs the migrations and prepares translations and static files at
# every start. --wait returns once the app is healthy, so the cache is purged only
# after the new static files are in place.
echo "==> Restarting web service..."
docker compose up -d --no-deps --wait web

echo "==> Purging Cloudflare static JS cache..."
curl -X POST "https://api.cloudflare.com/client/v4/zones/${CF_ZONE_ID}/purge_cache" \
  -H "Authorization: Bearer ${CF_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"prefixes":["alessandrokuz.com/static/"]}'

echo "==> Done."
