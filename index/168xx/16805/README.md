# 16805: implement Cauchy Product for Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16805](https://github.com/sympy/sympy/issues/16805) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2019-05-11 |
| **Updated** | 2021-09-29 |

## Body

This [post](https://stackoverflow.com/questions/55173555/symbolically-multiply-infinite-sums-in-sympy?rq=1) describes a the [Cauchy rewriting](https://en.wikipedia.org/wiki/Cauchy_product) of a product of Sums as a Sum or a product:

Here is a prototype solution, but I wonder if this is a good case for Mul postprocessing. My guess is that one wouldn't always want to do this, however. Maybe a transform/replace function would be better.
```python
def cpsum(s1, s2):
    """
    >>> from sympy.abc import n, t, x, theta
    >>> from sympy import Sum, Function, symbols, oo
    >>> p, q = symbols('p q', cls=Fumction)
    >>> eq = Sum(p(n, x)*theta(t)**n, (n, 0, oo))*Sum(q(n, x)*theta(t)**n, (n, 0, oo))
    >> cpsum(eq)
    Sum(theta**n*p(i, x)*q(-i + n, x), (i, 0, n), (n, 0, oo))
    """
    if s1.limits != s2.limits:
        return 'unmatching limits'
    (x, a, b) = s1.limits[0]
    if b != oo:
        return 'not infinite sum'
    r = s1.function / s2.function
    (n, d) = r.as_numer_denom()
    if r != 1 and not all(isinstance(i, Function) for i in (n, d)):
        return 'missing common function'
    if n.args != d.args:
        return 'args of functions not the same'
    if not all(x in i.args for i in (n, d)):
        return 'missing common summation variable'
    i = Dummy('i')
    ((n, sn), (d, sd)) = list(ordered([(n, s1.function), (d,
                              s2.function)]))
    return Sum(Sum(n.subs(x, i) * d.subs(x, x - i) * sn / n,
        (i, a, x)), (x, 0, b))
```

