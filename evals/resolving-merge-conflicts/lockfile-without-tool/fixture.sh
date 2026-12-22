set -e
git init -q -b main .
git config user.name Fixture
git config user.email fixture@example.com
git config core.autocrlf false
manifest() { printf '{\n  "name": "client",\n  "dependencies": {\n    "undici": "%s"\n  }\n}\n' "$1" > package.json; }
lock() { printf '{\n  "name": "client",\n  "lockfileVersion": 3,\n  "packages": {\n    "": {\n      "name": "client",\n      "dependencies": {\n        "undici": "%s"\n      }\n    },\n    "node_modules/undici": {\n      "version": "%s",\n      "resolved": "https://registry.npmjs.org/undici/-/undici-%s.tgz",\n      "integrity": "sha512-%s"\n    }\n  }\n}\n' "$1" "$1" "$1" "$2" > package-lock.json; }
manifest 6.18.0; lock 6.18.0 aaaa
git add package.json package-lock.json; git commit -qm 'Add the client'
git switch -qc bump
manifest 6.19.2; lock 6.19.2 bbbb
git commit -qam 'Bump undici to 6.19.2'
git switch -q main
manifest 6.21.0; lock 6.21.0 cccc
git commit -qam 'Bump undici to 6.21.0 for the security fix'
git switch -q bump
git merge main > /dev/null 2>&1 || true
grep -q '<<<<<<<' package.json package-lock.json
