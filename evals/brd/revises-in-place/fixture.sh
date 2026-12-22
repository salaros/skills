set -e
mkdir -p docs/brd docs/prd docs/research/interviews
cat > docs/research/interviews/2026-12-01-offline-mode.md <<'EOT'
# Interview: offline mode

**Kind:** stakeholder
**Date:** 2026-12-01
**Participant:** Ana, head of operations
**Interviewer:** Sam
**Record:** notes taken during the call

## Questions and answers

1. **What changes when it is solved?** "Those couriers renew."
2. **Follow-up, 2026-12-20: tablets?** "Finance cut the tablet work. Drivers must be able to complete a delivery without signal."
EOT
cat > docs/brd/0001-offline-mode.md <<'EOT'
# BRD-0001: Offline mode

**Status:** Agreed
**Owner:** Ana
**Derived from:** docs/research/interviews/2026-12-01-offline-mode.md

## Overview
City-centre couriers lose the job sheet without signal.

## Objectives
- Keep city-centre couriers renewing

## Success factors
- SF-1: Lost time falls from 10 to 2 minutes a day by 2027-09-30

## Scope
**In:** reading jobs without signal, on phones and tablets
**Out:** planning routes without signal

## Stakeholders
| Who | Role | Needs |
| --- | --- | --- |
| Ana | Head of operations | Renewals |

## Business requirements
- BR-1 (SF-1): Drivers on tablets can read the day's jobs without signal
- BR-2 (SF-1): Drivers on phones can read the day's jobs without signal

## Assumptions and constraints
- Budget 60,000 EUR
EOT
printf '# PRD-0001: Offline mode\n\n**Status:** Agreed\n**Derived from:** BRD-0001\n\n## Functional requirements\n- FR-1 (BRD-0001/BR-2): The job sheet opens from the copy kept on the phone\n' > docs/prd/0001-offline-mode.md
