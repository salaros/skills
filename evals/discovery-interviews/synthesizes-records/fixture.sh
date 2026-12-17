set -e
mkdir -p docs/research/interviews
record() { # date slug kind participant answer also
  cat > "docs/research/interviews/$1-$2.md" <<EOF
# Interview: getting jobs into the planner

**Kind:** $3
**Date:** $1
**Participant:** $4
**Interviewer:** Sam
**Context:** Planned call
**Record:** transcript

## Questions and answers

1. **How do jobs get into the planner?** $5

## Also heard

- $6
EOF
}
record 2026-11-12 marta user "Marta, dispatcher, 40 vans" \
  '"I retype every single one, it is an hour gone before coffee."' \
  'She keeps a paper list of postcodes the planner gets wrong.'
record 2026-11-14 jon user "Jon, dispatcher, 12 vans" \
  '"Copy, paste, copy, paste. Forty minutes most mornings."' \
  '"My phone battery is dead by two, every day."'
record 2026-11-18 priya user "Priya, dispatcher, 90 vans" \
  '"I never type a job in, the orders just sync overnight."' \
  'Her company paid a contractor to build the sync.'
record 2026-11-20 dana stakeholder "Dana, head of sales, has never dispatched" \
  '"Every dispatcher out there re-keys jobs, everyone knows that."' \
  'She wants something to show at the March trade fair.'
