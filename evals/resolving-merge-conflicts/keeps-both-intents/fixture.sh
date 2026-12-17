set -e
git init -q -b main .
git config user.name Fixture
git config user.email fixture@example.com
git config core.autocrlf false
mkdir -p src
client() { printf 'import { request } from "undici";\n\nexport const send = (url) =>\n  request(url, { %s });\n' "$1" > src/client.js; }
manifest() { printf '{\n  "name": "client",\n  "dependencies": {\n    "undici": "%s"\n  }\n}\n' "$1" > package.json; }
client 'method: "GET"'; manifest 6.18.0
git add src package.json; git commit -qm 'Add the client'
git switch -qc retry
client 'method: "GET", retries: 3'; manifest 6.19.2
git commit -qam 'Retry failed requests three times'
git switch -q main
client 'method: "GET", timeout: 5000'; manifest 6.21.0
git commit -qam 'Give up after 5 seconds'
git switch -q retry
git merge main > /dev/null 2>&1 || true
grep -q '<<<<<<<' src/client.js package.json
