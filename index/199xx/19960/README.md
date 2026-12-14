# 19960: trigsim doesn't simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19960](https://github.com/sympy/sympy/issues/19960) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-08-13 |
| **Updated** | 2020-08-23 |

## Body

`simplify(sec(x)**5+3*sec(x)**3*tan(x)**2)` outputs `(sec**3(x))(-3+4/cos(x)**2)`. Clearly should be `(sec**3(x))(-3+4sec(x)**2)`
