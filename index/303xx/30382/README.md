# 30382: Investigate removing `factor` calls from integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30382](https://github.com/sympy/sympy/issues/30382) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-01 |
| **Updated** | 2026-09-21 |

## Body

`integrate` currently uses `factor` as part of its integration process. Removing this factoring step was investigated, but doing so does not fully solve the class of integrals that motivated the change.

In particular, there are integrals where factoring the expression affects which integration rule can be applied successfully. Simply removing the factor call causes these integrals to fail rather than being handled by another existing rule.

There are also edge cases involving undefined functions where factoring can affect the form of the expression in ways that make the behavior more difficult to reproduce with the existing rules.

The attempted removal therefore did not provide a sufficient replacement for the current behavior.
