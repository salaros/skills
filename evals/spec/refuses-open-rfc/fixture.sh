set -e
mkdir -p docs/rfc
cat > docs/rfc/0001-background-jobs.md <<'EOF'
# RFC-0001: How should we run background jobs?

**Status:** Open
**Derived from:** https://example.com/issues/12
**Decider:** Ana

## Options

### OPT-1: a Postgres table
Workers poll with SKIP LOCKED.

### OPT-2: RabbitMQ
Workers consume from a durable queue.

## Resolution
<Filled by the decider>
EOF
