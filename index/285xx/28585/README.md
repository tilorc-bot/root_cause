# 28585: lambdify does not play well with piecewise expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28585](https://github.com/sympy/sympy/issues/28585) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2025-11-11 |
| **Updated** | 2026-09-24 |

## Body

When you call the function obtained by lamdify with vector arguments, the expressions in *all* the branches of the original piecewise expressions get computed *for all values*, including those that should be excluded by the conditions attached to the branches. This causes exceptions or warnings.

For instance, if a branch contains the computation of a square root, then that branch may get computed even for values that cause the square root argument to be negative *even if the condition attached to the branch says that that branch expression should not be used for those values*.

I will try to build a minimal example of the problem shortly.
