# 13133: Summation of 1/(n*(n + 1)*(2*n + 1)) , n=1 to infinity converges but symbolically evaluates to nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13133](https://github.com/sympy/sympy/issues/13133) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2017-08-15 |
| **Updated** | 2022-02-05 |

## Body

    >>> import sympy
    >>> sympy.__version__
    '1.1.1'
    >>> n = sympy.Symbol('n')
    >>> s = sympy.Sum(1/(n*(n + 1)*(2*n + 1)), [n, 1, sympy.oo])
    >>> s.doit()
    nan
    >>> sympy.N(s)
    0.227411277760219

The actual value is `3 - 4 log(2)`.
