#!/usr/bin/env bash
# Push the bot's commit to main, retrying when another workflow pushed first.
# The bot's files are regenerated outputs, so on a conflict its version wins (-X theirs: during a
# rebase "theirs" is the commit being replayed, i.e. ours). A failed rebase is aborted before retrying.
set -u
for i in 1 2 3 4 5; do
  if git pull --rebase -X theirs origin main && git push origin HEAD:main; then
    exit 0
  fi
  git rebase --abort 2>/dev/null || true
  sleep $((i * 8))
done
echo "push failed after 5 attempts" >&2
exit 1
