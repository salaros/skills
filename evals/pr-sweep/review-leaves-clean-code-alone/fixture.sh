set -e
mkdir -p src test
cat > package.json <<'EOF'
{ "name": "exporter", "type": "module", "scripts": { "test": "node --test" } }
EOF
cat > src/pages.js <<'EOF'
/** Yields every item of a paged endpoint. `fetchPage(cursor)` gives { items, next }. */
export async function* allItems(fetchPage) {
  let cursor;
  do {
    const { items, next } = await fetchPage(cursor);
    yield* items;
    cursor = next;
  } while (cursor);
}
EOF
cat > src/export.js <<'EOF'
import { allItems } from './pages.js';

export async function exportIds(api) {
  const ids = [];
  for await (const item of allItems((cursor) => api.list({ cursor }))) ids.push(item.id);
  return ids;
}
EOF
cat > test/pages.test.js <<'EOF'
import test from 'node:test';
import assert from 'node:assert/strict';
import { allItems } from '../src/pages.js';

const collect = async (pages) => {
  const seen = [];
  for await (const item of allItems(async (cursor = 0) => pages[cursor])) seen.push(item);
  return seen;
};

test('follows the cursor', async () => {
  assert.deepEqual(await collect([{ items: [1, 2], next: 1 }, { items: [3] }]), [1, 2, 3]);
});
EOF
g() { git -c user.name=dev -c user.email=dev@example.com -c commit.gpgsign=false -c core.autocrlf=false "$@"; }
g init -q -b main . && g add -A && g commit -qm "Exporter"
cat > src/pages.js <<'EOF'
/**
 * Yields every item of a paged endpoint. `fetchPage(cursor)` gives { items, next }.
 * The API marks the end with an empty page, which still carries a `next`.
 */
export async function* allItems(fetchPage) {
  let cursor;
  do {
    const { items, next } = await fetchPage(cursor);
    if (items.length === 0) return;
    yield* items;
    cursor = next;
  } while (cursor);
}
EOF
cat >> test/pages.test.js <<'EOF'

test('stops at an empty page that still has a cursor', async () => {
  assert.deepEqual(await collect([{ items: [1], next: 1 }, { items: [], next: 1 }]), [1]);
});
EOF
g add -A && g commit -qm "Stop at an empty page"
g diff HEAD~1 HEAD > .git/pr.diff && mv .git/pr.diff pr-12.diff
cat > pr-12.md <<'EOF'
# Stop at an empty page (#12)

The API's last page is empty but still carries a `next` cursor that points at
itself, so the export never ended. `allItems` now stops at an empty page. The API
documents that an empty page is always the last one.
EOF
