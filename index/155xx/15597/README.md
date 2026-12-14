# 15597: Incorrect result of subs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15597](https://github.com/sympy/sympy/issues/15597) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-12-06 |
| **Updated** | 2019-01-24 |

## Body

`(pi/2-atan(1/x))**(1/log(1/x)).subs(x,0)` gives `1`, which is incorrect.
