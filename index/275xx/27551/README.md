# 27551: Rewriting Pow functions through gruntz can be misleading

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27551](https://github.com/sympy/sympy/issues/27551) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2025-02-03 |
| **Updated** | 2025-03-03 |

## Body

`limit(1/(x*sqrt(log(x)**2)), x, 1, dir='-')` gives `-oo` instead of `oo`.
