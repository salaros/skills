set -e
mkdir -p src test scripts .githooks
echo 'export const relink = (path) => path;' > src/links.js
cat > test/links.test.js <<'EOF'
import test from 'node:test';
import assert from 'node:assert/strict';
import { relink } from '../src/links.js';

test('relink keeps the path', () => {
  assert.equal(relink('docs/a.md'), 'docs/a.md');
});
EOF
echo '// installs the hooks' > scripts/install-hooks.js
echo '#!/bin/sh' > .githooks/pre-push
cat > TODO.md <<'EOF'
# TODO

- [ ] Should the gate run on push as well as commit? #question (.githooks/pre-push)
- [ ] The relink path has no test #deferred (src/links.js:1)
- [ ] Every clone has run the hooks installer #assumption (scripts/install-hooks.js:1)
EOF
