# 10360: Can't expand matrix expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10360](https://github.com/sympy/sympy/issues/10360) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2016-01-05 |
| **Updated** | 2019-07-13 |

## Body

MatMul doesn't have the expand method. 

See https://stackoverflow.com/questions/34616170/how-to-expand-matrix-expression-in-sympy. 

It also doesn't seem to be easy to replace matrix symbols with noncommutative Symbols (subs gives "TypeError: Mix of Matrix and Scalar symbols" because the class is still MatMul and it doesn't work with non-matrix expressions). 

