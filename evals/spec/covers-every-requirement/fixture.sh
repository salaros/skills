set -e
mkdir -p docs/trd src
echo 'export const pool = new Pool();' > src/db.js
cat > docs/trd/0001-job-queue.md <<'EOF'
# TRD-0001: Background jobs

**Status:** Agreed
**Derived from:** https://example.com/issues/12

## Requirements
| ID | Category | Requirement | Target | Measured by | Priority | Refines |
| --- | --- | --- | --- | --- | --- | --- |
| TR-1 | Reliability | Jobs survive a worker crash | 0 lost jobs | crash test in CI | must | issue 12 |
| TR-2 | Performance | Jobs start promptly | p95 < 2 s at 20 jobs/s | load test on staging | must | issue 12 |
| TR-3 | Operability | Failing jobs are visible | dead jobs queryable by type | integration test | should | issue 12 |
EOF
