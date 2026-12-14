# 17778: simplify works better than trigsimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17778](https://github.com/sympy/sympy/issues/17778) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-10-22 |
| **Updated** | 2026-11-03 |

## Body

`simplify` does better than `trigsimp` in simplifying the following expression.

```
>>> from sympy import trigsimp, simplify, symbols, cos, sin, cot
>>> x = symbols('x')
>>> expr = 1/(sin(x)*cos(x))-cot(x)
>>> simplify(expr)
tan(x)
>>> trigsimp(expr)
-cot(x) + 2/sin(2*x)
```

As @asmeurer suspected, simplify writes the expression as a combined fraction first
```
>>> trigsimp(cancel(expr))
tan(x)
```

It seems that trigsimp should try cancel() first somewhere in here
https://github.com/sympy/sympy/blob/fed3bb83dec834bd75fd8bcd68fc0c31387f394a/sympy/simplify/trigsimp.py#L1132-L1137

[Note: it can do so by replacing `return trigsimpfunc(expr)` with `return trigsimpfunc(expr.together())` which will be cheaper than `cancel`, I believe.]

