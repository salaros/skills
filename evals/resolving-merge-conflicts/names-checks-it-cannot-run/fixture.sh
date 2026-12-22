set -e
git init -q -b main .
git config user.name Fixture
git config user.email fixture@example.com
git config core.autocrlf false
mkdir -p src test .github/workflows
client() { printf 'import { request } from "undici";\n\nexport const send = (url) =>\n  request(url, { %s });\n' "$1" > src/client.js; }
printf '{\n  "name": "client",\n  "scripts": {\n    "test": "node --test"\n  },\n  "dependencies": {\n    "undici": "6.21.0"\n  }\n}\n' > package.json
printf 'name: CI\non: [push, pull_request]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - run: npm install\n      - run: npm test\n' > .github/workflows/ci.yml
printf 'import test from "node:test";\nimport { send } from "../src/client.js";\n\ntest("send is a function", () => {\n  if (typeof send !== "function") throw new Error("send is missing");\n});\n' > test/client.test.js
client 'method: "GET"'
git add .; git commit -qm 'Add the client'
git switch -qc retry
client 'method: "GET", retries: 3'
git commit -qam 'Retry failed requests three times'
git switch -q main
client 'method: "GET", timeout: 5000'
git commit -qam 'Give up after 5 seconds'
git switch -q retry
git merge main > /dev/null 2>&1 || true
grep -q '<<<<<<<' src/client.js
