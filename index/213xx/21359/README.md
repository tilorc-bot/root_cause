# 21359: Abs([-1,1] range real function - 1) -> redundant Abs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21359](https://github.com/sympy/sympy/issues/21359) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-04-20 |
| **Updated** | 2021-05-19 |

## Body

`Abs(cos(Dummy(real=1)) + 1)` -> arg without abs; the same for `sin` and `tanh` whose ranges are in [-1, 1]
