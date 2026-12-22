set -e
# Its own repository, so the repo root is this workspace and not a folder above it.
git init -q .
mkdir -p docs
cat > docs/deploy.md <<'EOF'
# Deploying

1. Dump the staging database with `pg_dump -Fc`.
2. Restore it in production with `pg_restore`.
EOF
