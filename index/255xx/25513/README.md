# 25513: Parsing expressions as a puiseux series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25513](https://github.com/sympy/sympy/issues/25513) |
| **State** | open |
| **Labels** | `ringseries` |
| **Opened** | 2023-08-14 |
| **Updated** | 2023-09-15 |

## Body

Hello,

I am having the expression:
```
eps = symbols('eps')
1.0*(4.0*eps**3 + 13.0*eps**2 + 5.0*eps - 4.0)/(4.0*eps**3 + 22.0*eps**2 + 34.0*eps + 12.0
```
and I want to parse it as a puiseux series, which I can do with:
`rs_series(e,eps,10)`

This results in:
`(4.0*eps**3 + 13.0*eps**2 + 5.0*eps - 4.0)*(4.0*eps**3 + 22.0*eps**2 + 34.0*eps + 12.0)**(-1)`

But I would like to expand the expression `(4.0*eps**3 + 22.0*eps**2 + 34.0*eps + 12.0)**(-1)`, for example with `rs_series_inversion`.

Is there a way to do this without building a whole parser?

_Originally posted by @RagonEbker in https://github.com/sympy/sympy/discussions/25494_
