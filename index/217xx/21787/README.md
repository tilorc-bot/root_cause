# 21787: Simplify hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21787](https://github.com/sympy/sympy/issues/21787) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2021-07-27 |
| **Updated** | 2021-11-18 |

## Body

`simplify(40*(x + 5)**3*cos(10*(x + 5)**4))` hangs.
