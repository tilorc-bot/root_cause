# 21100: Mul with matrices doesn't respect evaluate=False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21100](https://github.com/sympy/sympy/issues/21100) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2021-03-16 |
| **Updated** | 2021-11-29 |

## Body

`Mul(-1, Matrix([[1,0],[0,1]]), evaluate=False)` returns `Matrix([[-1,0],[0,-1]])` instead of unevaluated expression. 
