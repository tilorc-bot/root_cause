# 15989: Raise 'NotImplementedError' when solving equation 'x-sin(x)==0'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15989](https://github.com/sympy/sympy/issues/15989) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-02-15 |
| **Updated** | 2019-02-16 |

## Body

When typing sympy.solve('x-sin(x)', 'x'), it raise NotImplementedError.
