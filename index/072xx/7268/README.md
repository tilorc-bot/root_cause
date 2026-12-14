# 7268: Lambdify square roots fails?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7268](https://github.com/sympy/sympy/issues/7268) |
| **State** | open |
| **Labels** | `SymPy Live`, `utilities.lambdify` |
| **Opened** | 2014-03-13 |
| **Updated** | 2019-04-08 |

## Body

Try the following in sympy (with x declared a symbol):

expr_1 = x*_2+2_x+5
lam_1 = lambdify(x, expr_1, "numpy")
lam_1(1)

> 8

All good. Now:

expr_2 = sqrt(x*_2 + 2_x + 5)
lam_2 = lambdify(x, expr_2, "numpy")
lam_2(1)

> AttributeError: sqrt

For some reason, lambdify seems to fail to convert square-root expressions. I would have expected the output to be the square root of 8, or about 2.83.

This seems like a fairly important failure.

Note that the following seems to work:
expr_3 = (x**2 + 2*x + 5)**0.5
lam_3 = lambdify(x, expr_3, "numpy")
lam_3(1)

> 8**0.5

This also seems to be only a problem with square roots.

expr_4 = (x**2 + 2*x + 5)**(1/4)
lam_4 = lambdify(x, expr_4, "numpy")
lam_4(1)

> 8**0.25

