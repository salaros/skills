set -e
mkdir -p docs/rfc
cat > docs/rfc/0001-background-jobs.md <<'EOF'
# RFC-0001: How should we run background jobs?

**Status:** Accepted
**Derived from:** https://example.com/issues/12
**Decider:** Ana

## Criteria
- C-1 (must): survives a restart without losing jobs

## Options

### OPT-1: a Postgres table
Workers poll with SKIP LOCKED.

### OPT-2: RabbitMQ
Workers consume from a durable queue.

## Resolution
OPT-1, the Postgres table. It gives up fan-out to several consumers. 2026-06-02.
EOF
