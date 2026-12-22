set -e
# Its own repository, so the repo root is this workspace and not a folder above it.
git init -q .
mkdir -p src
cat > src/parse.js <<'EOF'
export function parseAmount(text) {
  return Number.parseFloat(text);
}
EOF
