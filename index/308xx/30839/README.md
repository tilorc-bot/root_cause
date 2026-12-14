# 30839: Open PRs for closed issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30839](https://github.com/sympy/sympy/issues/30839) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-24 |
| **Updated** | 2026-11-24 |

## Body

Per https://github.com/sympy/sympy/issues/30802#issuecomment-6386676432, I ran a script to find a list of open PRs that reference closed issues:

```
gh pr list --repo sympy/sympy --state open --limit 2000 --json number --jq '.[] | .number' | while read pr; do

  states=$(gh api graphql -F pr=$pr -f query='
    query($pr: Int!) {
      repository(owner: "sympy", name: "sympy") {
        pullRequest(number: $pr) {
          closingIssuesReferences(first: 50) {
            nodes { state }
          }
        }
      }
    }' --jq '.data.repository.pullRequest.closingIssuesReferences.nodes[].state' 2>/dev/null)

  # Debug print to see what states are returned
  # echo "Checking PR #$pr... States found:"
  # echo "$states"
  # echo "----------------------"

  if [ -n "$states" ] && ! echo "$states" | grep -q "OPEN"; then
    echo "#$pr"
  fi
done
```

Edit:
---
Most have been closed; the following require manual review.
- #10550: also targets still-open #10534.
- #27413: linked issue was closed by a merge into a fork.
- #17771: its reported example remains unresolved.
- #18174, #17097: equation manipulation was not addressed by the linked fix.
- #30213: maintainers describe the nsimplify behavior as intentional.
- #28800: documentation work differs from the linked runtime bug, closed as a duplicate.
- #23498: issue closed as a duplicate involving competing binomial conventions.
- #10733: broad solver rewrite with work beyond the closed issues.
