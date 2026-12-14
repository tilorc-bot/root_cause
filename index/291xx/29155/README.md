# 29155: Add autonomous agents restriction to AI policy and human verification to PR template

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29155](https://github.com/sympy/sympy/issues/29155) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-13 |
| **Updated** | 2026-02-14 |

## Body


An autonomous AI agent called crabby-rathbun opened PR #29145 after causing a similar incident on matplotlib (matplotlib/matplotlib#31132). The current AI policy does not explicitly address autonomous agents assuming every contributor is a human who chose to use AI as a tool. This gap.

Two changes are needed:

Add an Autonomous Agents section to doc/src/contributing/ai-generated-code-policy.rst explicitly banning agent accounts, citing GitHub's ToS violation.
Add a human verification checkbox to .github/PULL_REQUEST_TEMPLATE.md.
