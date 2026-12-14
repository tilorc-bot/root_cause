#!/usr/bin/env bash
# Open add-issue PRs for issue numbers read from stdin, oldest first, until
# MAX PRs have actually been opened. Issues that already have a branch
# (open_issue_pr.sh exit 3) do not use up a slot, so a few stuck issues
# cannot stall discovery. Used by the add-new-issues workflow.
#
#   python tools/sync_index.py --list-missing | sort -n | tools/open_missing_prs.sh 5
set -uo pipefail
max="${1:?usage: open_missing_prs.sh MAX}"
[[ "$max" =~ ^[0-9]+$ ]] || { echo "MAX must be a number" >&2; exit 2; }
open_pr="${OPEN_ISSUE_PR:-$(dirname "$0")/open_issue_pr.sh}"
opened=0
while [ "$opened" -lt "$max" ] && read -r n; do
  "$open_pr" "$n"
  rc=$?
  if [ "$rc" -eq 0 ]; then
    opened=$((opened + 1))
  elif [ "$rc" -ne 3 ]; then
    echo "issue $n: open_issue_pr.sh failed with exit $rc" >&2
    exit "$rc"
  fi
done
echo "opened $opened PR(s)"
