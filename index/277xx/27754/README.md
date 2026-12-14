# 27754: `Eq(y - sqrt(x), y + sqrt(x))` should simplify to `Eq(x, 0)`, but doesn't

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27754](https://github.com/sympy/sympy/issues/27754) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-13 |
| **Updated** | 2025-03-15 |

## Body

`Eq(y - x, y + x).simplify()` simplifies to `Eq(x, 0)`, even if `x` can be complex. Yet `Eq(y - sqrt(x), y + sqrt(x)).simplify()` does nothing. Why?
