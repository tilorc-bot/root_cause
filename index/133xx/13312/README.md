# 13312: SymPy does not evaluate integrals of exponentials with symbolic parameter and limit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13312](https://github.com/sympy/sympy/issues/13312) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `series` |
| **Opened** | 2017-09-14 |
| **Updated** | 2021-10-14 |

## Body

This ought to be easy:

    >>> var("a b t")
    (a, b, t)
    >>> integrate(exp(-a*t), (t,b,oo))
    Integral(exp(-a*t), (t, b, oo))

