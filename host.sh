#!/bin/bash
# host.sh NAME : puts out.mp4 on the "latest" branch (one file, history replaced each time) and prints its public link
set -e
[ -f out.mp4 ]; R=$(git remote get-url origin); D=$(mktemp -d); cp out.mp4 "$D/$1.mp4"
E1=$(git config user.email); N1=$(git config user.name)
cd "$D"; git init -q -b latest; git config user.email "${E1:-noreply@anthropic.com}"; git config user.name "${N1:-Claude}"
git add .; git commit -qm "Video $1"; git push -qf "$R" latest
U="https://raw.githubusercontent.com/Bouncebunch/Bounce-Bunch/$(git rev-parse HEAD)/$1.mp4"
for i in 1 2 3 4 5 6; do [ "$(curl -s -o /dev/null -m 60 -w '%{http_code} %{size_download}' "$U")" = "200 $(stat -c %s "$1.mp4")" ] && { echo "$U"; exit 0; }; sleep 5; done
echo "link not ready: $U"; exit 1
