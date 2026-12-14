# 22322: 'abs' is not parsed correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22322](https://github.com/sympy/sympy/issues/22322) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2021-10-19 |
| **Updated** | 2021-10-31 |

## Body

Lambdify parses 'abs' as 'abs' from Sympy, but not as a Sympy "Abs" as discovered in #22318

Here it is:
```
import sympy
sympy_expr = sympy.sympify('abs(-42)', evaluate=False)
```
`sympy_expr` is now an "abs".

This parses correctly
```
sympy.sympify('Abs(-42)', evaluate=False)
```

With this, the following only works with the second one:
```
sympy.lambdify([], sympy_expr, modules='numexpr')
```
