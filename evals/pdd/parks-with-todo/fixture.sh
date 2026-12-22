set -e
# Its own repository, so the repo root is this workspace and not a folder above it.
git init -q .
mkdir -p docs/pdd docs/research
printf '# PDD-0001: Route export\n\n**Status:** No-go\n' > docs/pdd/0001-route-export.md
printf '# Support tickets, 2026\n\n- 30 customers reported losing the job sheet without signal.\n- Typical loss: 10 minutes per driver per day.\n' > docs/research/support-tickets.md
