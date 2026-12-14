# 31254: solveset introduces spurious roots when combining logarithms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31254](https://github.com/sympy/sympy/issues/31254) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-12-11 |

## Body

`solveset` returns `Reals` for `2*log(x) - log(x**2) = 0`. The expected result is `Interval.open(0, oo)`.

```python
>>> from sympy import S, log, solveset, symbols
>>> x = symbols("x", real=True)
>>> f = 2*log(x) - log(x**2)
>>> solveset(f, x, domain=S.Reals)
Reals
>>> f.subs(x, -1)
2*I*pi
```

The expression is zero for `x > 0`, equals `2*I*pi` for `x < 0`, and is undefined at zero.

`_solve_logarithm` uses `logcombine(..., force=True)`, which assumes positive arguments and reduces the expression to `0`. 

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
