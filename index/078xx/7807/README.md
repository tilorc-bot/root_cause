# 7807: Sympy.acosh issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7807](https://github.com/sympy/sympy/issues/7807) |
| **State** | open |
| **Labels** | `assumptions`, `functions` |
| **Opened** | 2014-07-30 |
| **Updated** | 2019-04-07 |

## Body

sympy.acosh(1/4) outputs I*pi/2, but this is inccorect.

sympy.acosh(2).is_bounded outputs None.

