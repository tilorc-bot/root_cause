# 26618: Nonstandard meaning of integral with a single limit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26618](https://github.com/sympy/sympy/issues/26618) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-05-22 |
| **Updated** | 2024-05-29 |

## Body

From a definite integral I obtained a result with several integrals with only a single limit (drawn on the top). I had not encountered this syntax before, and looking it up, it seems that it is (at least sometimes) used to indicate that the limit should be the original variable. I.g. (from [Quora](https://www.quora.com/How-do-I-solve-a-definite-integral-with-only-one-limit-given)) $$\displaystyle F(x) = \int_1\frac{1}{x}\mathrm{d}x = \int_{u=1}^{x}\frac{1}{u}\mathrm{d}u=\log{x}$$

Sympy, however, uses this notation for something completely different (after scrolling sufficiently through the docs to [here](https://docs.sympy.org/latest/modules/integrals/integrals.html#sympy.integrals.integrals.integrate)):

-  a symbol – indefinite integration
-  **a tuple (symbol, a) – indefinite integration with result given with `a` replacing `symbol`**
-  a tuple (symbol, a, b) – definite integration

