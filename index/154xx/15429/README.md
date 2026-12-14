# 15429: integrate function isn't very swole

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15429](https://github.com/sympy/sympy/issues/15429) |
| **State** | open |
| **Labels** | `integrals`, `integrals.manualintegrate` |
| **Opened** | 2018-10-26 |
| **Updated** | 2018-10-26 |

## Body

When you try to integrate:

`15*sin(x/5)*sin(x/3)*sin(x)/x**3`

It hangs.

https://www.integral-calculator.com/ does it successfully tho
