# 27991: Subs raises TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27991](https://github.com/sympy/sympy/issues/27991) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-04-24 |
| **Updated** | 2025-04-24 |

## Body

`im(Sum(-(-e^i)**n*e^i/(2*(n + 1/2)), (n, 0, oo))).subs(Sum(-(-e^i)**n*e^i/(2*(n + 1/2)), (n, 0, oo)), -e^i*Sum((-e^i)**n/(n + 1/2), (n, 0, oo))/2)` raises `TypeError`.
