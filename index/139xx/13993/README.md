# 13993: Piecewise within a Sum does not infer from summation limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13993](https://github.com/sympy/sympy/issues/13993) |
| **State** | open |
| **Labels** | `assumptions`, `tensor` |
| **Opened** | 2018-01-22 |
| **Updated** | 2018-08-31 |

## Body

This result could be simpler: 
```
x = IndexedBase("x")
i, j = symbols("i j", cls=Idx)
n = symbols("n")
Sum(Sum(x[j], (j, 1, n)).diff(x[i]), (i, 1, n)).doit()
```
returns `Sum(Piecewise((1, (i >= 1) & (i <= n)), (0, True)), (i, 1, n))`. Correct, but it really should be `n`.

Perhaps not automatically, but at least when `simplify` is applied to such a sum, could it make an inference about the Piecewise from the limits of summation on `i`? 
