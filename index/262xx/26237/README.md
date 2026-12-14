# 26237: [feat] Viete expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26237](https://github.com/sympy/sympy/issues/26237) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-02-16 |
| **Updated** | 2025-02-23 |

## Body

polyfuncs has a `viete` function, but it doesn't do a simple expansion of the expression `prod(x + i for i in roots)`. Such a routine could be used to efficiently expand many linear factors in an expression:
```python
def vieta_expansion(cons):
    """return coefficients of prod(x+i for i in cons).expand()
    with the coefficient of x**n (with n = len(roots)) appearing
    first.

    Examples
    ========

    >>> 2*3*Poly(vieta_expansion((Rational(7,2),Rational(15,3))), x)
    Poly(6*x**2 + 51*x + 105, x, domain='QQ')
    >>> expand((2*x + 7)*(3*x + 15))
    6*x**2 + 51*x + 105
    >>> vieta_expansion((1,1))
    [1, 2, 1]
    >>> vieta_expansion((1,2))
    [1, 3, 2]
    """
    n = len(cons)
    c = [0]*(n + 1)
    c[0] = 1  # coeff of x**n
    for i in range(n):
        for j in range(i + 1, 0, -1):
            c[j] += cons[i]*c[j - 1]
    return c
```
