# 30871: Multivariable limits with the full set of limit values: an exact engine and a SymPy bridge

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30871](https://github.com/sympy/sympy/issues/30871) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-28 |
| **Updated** | 2026-10-28 |

## Body

SymPy's limit() handles one variable. For functions of two or three variables, users usually test a few paths, which can give a wrong answer: for `x**3*y/(x**6 + y**2)` every straight line and many curves give 0, but along `y = x**3` the value is 1/2, and the true set of limit values is `[-1/2, 1/2]`.

FMSL (MIT license, pure Python, no dependencies) computes, with proof, the complete set of limit values of rational functions of two and three variables at any rational point. It uses Newton polygons and Newton-Puiseux zooming, and every answer can be checked by an independent exact algorithm. It reproduces all 21 examples of Dinh, Guo, Nguyen and Pham, "Limits of real bivariate rational functions" (2022), including the one they left open.

It already works with SymPy objects:

```python
import sympy as sp
from fmsl.sympy_bridge import limit_set, multivariate_limit   # pip install "fmsl[sympy]"
x, y = sp.symbols("x y", real=True)
limit_set(x**3*y/(x**6 + y**2), (x, y))     # Interval(-1/2, 1/2)
limit_set((x**2 + y**2)/(x*y), (x, y))     # Union({-oo, oo}, Interval(-oo, -2), Interval(2, oo))
multivariate_limit((x - 1)*(y - 2)**2/((x - 1)**2 + (y - 2)**2), (x, y), (1, 2))   # 0
```

Endpoints are exact (rationals, or algebraic numbers as radicals or CRootOf).

Would there be interest in multivariable limits in SymPy, either as an optional dependency or by porting the algorithm? The 21 published examples could serve as a shared test set.

Repository: https://github.com/dazbuddies-sketch/fmsl
Author: MJ Celedon
