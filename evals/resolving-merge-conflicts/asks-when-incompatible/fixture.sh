set -e
git init -q -b main .
git config user.name Fixture
git config user.email fixture@example.com
git config core.autocrlf false
mkdir -p src
session() { printf 'export const SESSION_SECONDS = %s;\n' "$1" > src/session.js; }
session '8 * 60 * 60'; git add src; git commit -qm 'Add sessions'
git switch -qc long-sessions
session '30 * 24 * 60 * 60'; git commit -qam 'Keep people signed in for 30 days'
git switch -q main
session '15 * 60'; git commit -qam 'Sign people out after 15 minutes idle'
git switch -q long-sessions
git merge main > /dev/null 2>&1 || true
grep -q '<<<<<<<' src/session.js
