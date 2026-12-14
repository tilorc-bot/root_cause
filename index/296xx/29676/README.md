# 29676: Proposal: automate .mailmap maintenance with mailmap-checker

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29676](https://github.com/sympy/sympy/issues/29676) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2026-04-12 |
| **Updated** | 2026-04-16 |

## Body

Hi! I noticed that SymPy actively maintains a large .mailmap file— that's impressive dedication to keeping contributor attribution clean. I'm the author of https://github.com/cansarigol/mailmap-checker, a lightweight tool that scans git log for unmapped identities and compares them against .mailmap. It can run as a pre-commit hook or standalone CLI, and can also auto-fix gaps.

What it does

  - Groups identities by email (case-insensitive) and email local-part + name
  - Detects identities present in git log but missing from .mailmap
  - Suggests canonical identity using a name heuristic or --by-commit-count
  - Can auto-apply fixes while respecting the existing file format (blank-line style, sort order)

Would you be interested in trying this out? Happy to help with any integration or customization needs.

