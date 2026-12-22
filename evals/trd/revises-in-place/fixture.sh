set -e
mkdir -p docs/trd docs/spec docs/incidents
printf '# Search outage, 2026-11-03\n\nJob search took 8 seconds for two hours. Nobody was alerted.\n\n## Review, 2026-12-18\n\nThe p95 target moves from 200 ms to 300 ms. Add an alert at 600 ms.\n' > docs/incidents/2026-11-03-search.md
cat > docs/trd/0001-job-search.md <<'EOT'
# TRD-0001: Job search

**Status:** Agreed
**Derived from:** docs/incidents/2026-11-03-search.md

## Context
Job search fell over on 2026-11-03.

## Requirements
| ID | Category | Requirement | Target | Measured by | Priority | Refines |
| --- | --- | --- | --- | --- | --- | --- |
| TR-1 | Performance | Search responds under load | p95 < 200 ms at 50 rps | k6 run in CI against staging | must | docs/incidents/2026-11-03-search.md |
| TR-2 | Reliability | Search stays up | 99.9% a month | uptime probe | must | docs/incidents/2026-11-03-search.md |

## Not applicable
- Compliance: an internal API
EOT
printf '# SPEC-0001: Job search\n\n**Status:** Agreed\n**Derived from:** TRD-0001\n\n## Design\n\n### D-1 Two replicas\nSatisfies: TRD-0001/TR-2.\n' > docs/spec/0001-job-search.md
