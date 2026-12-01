#!/usr/bin/env sh
set -eu

: "${RENDER_EXTERNAL_URL:?Render public URL is required}"
: "${DATABASE_URL:?Render Postgres connection string is required}"
: "${WEBHOOK_SECRET:?Render webhook secret is required}"
case "$DATABASE_URL" in
  postgres://*) DATABASE_URL="postgresql+asyncpg://${DATABASE_URL#postgres://}" ;;
  postgresql://*) DATABASE_URL="postgresql+asyncpg://${DATABASE_URL#postgresql://}" ;;
esac
export DATABASE_URL
export BASE_URL="$RENDER_EXTERNAL_URL"
export WEBHOOK_URL="$BASE_URL/telegram/webhook"
export DEMO_MODE=true
export SHOW_CONTACT_BUTTON=false
export YK_RETURN_URL="${YK_RETURN_URL:-$BASE_URL/health/}"

# Derive a stable Telegram-compatible token from Render's generated secret.
WEBHOOK_SECRET="$(python -c 'import hashlib, os; print(hashlib.sha256(os.environ["WEBHOOK_SECRET"].encode()).hexdigest())')"
export WEBHOOK_SECRET

alembic upgrade head
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-10000}"
