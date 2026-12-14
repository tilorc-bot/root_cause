# 6385: Analytic Sums for MatMul._entry

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6385](https://github.com/sympy/sympy/issues/6385) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2012-06-11 |
| **Updated** | 2021-11-19 |

## Body

```
Currently MatMul[i,j] creates an Add with a bunch of arguments. 

Once PR https://github.com/sympy/sympy/pull/1337/ gets in we should consider shifting MatMul[i,j] to use analytic Sums rather than explicit Adds. 

I.e. if our matrix looks like 

    X = FunctionMatrix(1000, 1000, Lambda((i,j), i+j)

Then 

    (X*X)[100,100] 

Can be solved analytically. Actually, (X*X) might be completely analytically solvable.
```

Original issue for #6385: http://code.google.com/p/sympy/issues/detail?id=3286
Original author: https://code.google.com/u/109882876523836932473/

