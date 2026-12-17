set -e
mkdir -p docs/pdd
cat > docs/pdd/0001-offline-mode.md <<'EOF'
# PDD-0001: Offline mode

**Status:** Go
**Owner:** Ana

## Problem
Drivers lose the job sheet without signal, about 10 minutes a day.

## Success
- OUT-1: Lost time falls from 10 to 2 minutes a day by 2027-09-30

## Verdict
Go. Fewer than 10 customers reporting the problem would reverse it.
EOF
