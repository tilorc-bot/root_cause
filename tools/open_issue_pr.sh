#!/usr/bin/env bash
# Open a pull request that requests a catalogue entry for one SymPy issue.
#
#   tools/open_issue_pr.sh 31760
#
# Run by the add-issue and add-new-issues workflows (GH_TOKEN = workflow
# token, contents/pull-requests/checks write). The PR contains:
#   index/<shard>/<n>/{issue.json,README.md}   fresh machine record
#   catalogue/<shard>/<n>/entry.json           placeholder {"state": "requested"}
# and gets a failing "validate" check until the placeholder is replaced by a
# complete entry (normally by the private automation's Codex review).
# PR titles and bodies never link the upstream issue (that would post a
# "mentioned this" event on it); the index record in the diff has the link.
set -euo pipefail

n="${1:?usage: open_issue_pr.sh ISSUE_NUMBER}"
[[ "$n" =~ ^[1-9][0-9]{0,6}$ ]] || { echo "not an issue number: $n" >&2; exit 2; }
repo="${GITHUB_REPOSITORY:?}"
branch="add-issue/$n"
shard=$(printf '%03dxx' $((n / 100)))

if git ls-remote --exit-code --heads origin "$branch" >/dev/null 2>&1; then
  echo "issue $n: branch $branch already exists, skipping"
  exit 0
fi
entry="catalogue/$shard/$n/entry.json"
if [[ -f "$entry" ]] && ! grep -q '"state": "requested"' "$entry"; then
  echo "issue $n: already has a catalogue entry on main, skipping"
  exit 0
fi

git switch -q -c "$branch"
python tools/sync_index.py --issue "$n"
mkdir -p "catalogue/$shard/$n"
printf '{\n  "schema_version": 1,\n  "issue": %d,\n  "state": "requested"\n}\n' "$n" > "$entry"
git add "index/$shard/$n" "$entry"
git -c user.name=tilorc-bot -c user.email=309221022+tilorc-bot@users.noreply.github.com \
  commit -q -m "Request a catalogue entry for issue $n" \
  -m "Adds the index record and a placeholder entry. Opened by the add-issue workflow." \
  -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -q origin "$branch"

body=$(cat <<EOF
Requests a catalogue entry for issue $n. The issue title and link are in the index record in this PR (\`index/$shard/$n/README.md\`).

This PR adds the machine-written index record and a placeholder \`$entry\`. The **validate** check fails until the placeholder is replaced by a complete entry: kind, a reproduction script (or a listed reason why none is possible), symptom and code location for bugs, the last run of the script on SymPy master, and provenance.

The private automation's review normally fills it in: it pushes the entry, the script and any duplicate judgment to this branch, which also starts the **run-repros** check.

Opened by the add-issue workflow.
EOF
)
url=$(gh pr create --repo "$repo" --base main --head "$branch" --title "Catalogue issue $n" --body "$body")
echo "opened $url"

# A PR opened with the workflow token starts no pull_request workflows, so
# report the validation result here as the "validate" check on the head.
set +e
summary=$(python tools/validate.py --pr-base origin/main 2>&1)
status=$?
set -e
conclusion=$([[ $status -eq 0 ]] && echo success || echo failure)
jq -n --arg sha "$(git rev-parse HEAD)" --arg c "$conclusion" --arg s "${summary:0:60000}" \
  '{name: "validate", head_sha: $sha, status: "completed", conclusion: $c,
    output: {title: (if $c == "success" then "Catalogue valid" else "Entry incomplete" end), summary: $s}}' \
  | gh api "repos/$repo/check-runs" --input - >/dev/null
echo "validate: $conclusion"
git switch -q main
