#!/usr/bin/env bash
# Copy generated files to the "output" branch (keeps main free of bot commits).
# Usage: tools/publish-output.sh <folder> <what>
set -euo pipefail
src="$1"; what="$2"
repo="https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
work="$(mktemp -d)"
for attempt in 1 2 3; do
  rm -rf "$work" && mkdir -p "$work" && cd "$work"
  if git clone -q --depth 1 --branch output "$repo" . 2>/dev/null; then :; else
    git init -q && git checkout -q --orphan output && git remote add origin "$repo"
  fi
  cp -f "$src"/* .
  git add -A
  if git diff --cached --quiet; then echo "no change"; exit 0; fi
  git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    commit -q -m "Update ${what}"
  if git push -q origin output; then echo "published ${what}"; exit 0; fi
  sleep $((attempt * 5))
done
echo "could not push after 3 tries" >&2; exit 1
