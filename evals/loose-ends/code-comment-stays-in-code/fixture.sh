set -e
mkdir -p src
cat > src/parse.js <<'EOF'
export function parseAmount(text) {
  return Number.parseFloat(text);
}
EOF
