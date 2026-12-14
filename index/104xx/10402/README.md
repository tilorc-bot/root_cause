# 10402: Pow evaluates with precision though its base does not

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10402](https://github.com/sympy/sympy/issues/10402) |
| **State** | open |
| **Labels** | `Wrong Result`, `core.evalf` |
| **Opened** | 2016-01-16 |
| **Updated** | 2019-03-20 |

## Body

An expression, `z`, is zero:

``` python
>>> z
-sinh(log(1 + sqrt(2)))**2 + 1
>>> z.rewrite(exp).equals(0)
True
>>> factor(z.rewrite(exp))
0
```

Without simplification it cannot be evaluated with precision but when it is squared, it appears to have precision. This can't be right:

``` python
>>> z.n()._prec
1
>>> (z**2).n()._prec
53
```

