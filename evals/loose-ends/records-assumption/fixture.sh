set -e
mkdir -p docs
cat > docs/deploy.md <<'EOF'
# Deploying

1. Dump the staging database with `pg_dump -Fc`.
2. Restore it in production with `pg_restore`.
EOF
echo '# Shop' > README.md
