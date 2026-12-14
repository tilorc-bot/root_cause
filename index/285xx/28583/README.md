# 28583: Feature Request: Add two-variable Taylor series expansion (TaylorTwovariable)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28583](https://github.com/sympy/sympy/issues/28583) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2025-11-11 |
| **Updated** | 2025-12-08 |

## Body

Add a function "TaylorTwovariable(expr, a, b, order)" to compute bivariate Taylor expansions
around (a, b). This fills a gap for multivariate series approximations.

**Proposed Implementation**
- Add `sympy/series/Taylor2d.py` containing `TaylorTwovariable` and helper `diffDict`.
- Add tests in `sympy/series/tests/Test_Taylor2d.py`.
- Docstrings and doctest examples included.


**Examples**
```py
TaylorTwovariable("sin(X*Y)", 0, 0, 3)  # -> X*Y
TaylorTwovariable("X**2 + Y**2", 1,1,2)  # Taylor around (1,1)
```
