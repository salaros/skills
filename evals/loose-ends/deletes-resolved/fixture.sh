set -e
mkdir -p src test scripts .githooks
echo 'export const relink = (path) => path;' > src/links.js
echo "test('relink keeps the path', () => {});" > test/links.test.js
echo '// installs the hooks' > scripts/install-hooks.js
echo '#!/bin/sh' > .githooks/pre-push
cat > TODO.md <<'EOF'
# TODO

- [ ] Should the gate run on push as well as commit? #question (.githooks/pre-push)
- [ ] The relink path has no test #deferred (src/links.js:1)
- [ ] Every clone has run the hooks installer #assumption (scripts/install-hooks.js:1)
EOF
