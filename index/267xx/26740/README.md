# 26740: Add a function to convert algebraic numbers to RootOf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26740](https://github.com/sympy/sympy/issues/26740) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-06-26 |
| **Updated** | 2024-06-26 |

## Body

I have written a function `rootof_reduce` which is analogous to Mathematica's RootReduce function:
https://reference.wolfram.com/language/ref/RootReduce.html

The idea is that any algebraic number has a canonical representation as a RootOf and so it is useful to be able to transform it into that form. I have used a function like this many times before although with different names like `algsimp`.

We should definitely add this function somehow but I'm putting it here to see if anyone has opinions about the API, function names etc. I also made a `rootof_reduce_deep` function that applies `rootof_reduce` recursively in an expression that contains many algebraic numbers.

An alternative interface is that the `RootOf` constructor could do this like `RootOf(sqrt(2 + sqrt(5)))`. Then perhaps the `rootof_reduce` function could be used for the deep version.
```python
from sympy.core.numbers import pure_complex
from sympy.core.sympify import _sympify
from sympy.polys.polyerrors import DomainError


def rootof_reduce(expr):
    """Express an algebraic number as RootOf.

    >>> rootof_reduce(sqrt(2 + sqrt(5)))
    CRootOf(x**4 - 4*x**2 - 1, 1)

    If the expression is a rational number or the root of a particularly simple
    polynomial then the RootOf will reduce to an ordinary algebraic expression.

    >>> rootof_reduce(1)
    1
    >>> rootof_reduce(1 + sqrt(2)*I)
    1 + sqrt(2)*I
    >>> rootof_reduce(-sqrt(3) - sqrt(2) + sqrt(2*sqrt(6) + 5))
    0

    An error will be raised if the expression has symbols or transcendental
    numbers:

    >>> rootof_reduce(pi)
    Traceback (most recent call last):
      ...
    sympy.polys.polyerrors.NotAlgebraic: pi does not seem to be an algebraic element
    """
    expr = _sympify(expr)

    if isinstance(expr, (Rational, RootOf)):
        return expr
    elif pure_complex(expr):
        return expr

    # Only an expression representing an algebraic number is allowed.
    # This will reject transcendental numbers, symbols etc.
    p = minpoly(expr, polys=True, domain=QQ)

    if p.degree() < 2:
        [r] = p.real_roots()
        return r

    if expr.is_real:
        candidates = p.real_roots()
    else:
        candidates = p.all_roots()

    for r in candidates:
        if p.same_root(r, expr):
            return r
    else:
        assert False


def sift(items, predicate, values):
    """Sift items by predicate.

    >>> is_even = lambda e: e % 2 == 0
    >>> e, o = sift(range(5), is_even, [True, False])
    >>> e
    [0, 2, 4]
    >>> o
    [1, 3]
    """
    results = [[] for _ in range(len(values))]
    for item in items:
        index = values.index(predicate(item))
        results[index].append(item)
    return results


def rootof_reduce_deep(expr):
    """Recursively replace all algebraic numbers in expr with RootOf.

    >>> rootof_reduce_deep(y**2 + 3 + sqrt(2 + sqrt(5)))
    y**2 + CRootOf(x**4 - 12*x**3 + 50*x**2 - 84*x + 44, 1)

    """
    expr = _sympify(expr)

    def is_algebraic(e):
        return bool(e.is_algebraic and e.is_number)

    if is_algebraic(expr):
        return rootof_reduce(expr)
    elif expr.is_Add or expr.is_Mul:
        alg, args = sift(expr.args, is_algebraic, [True, False])
        if not alg:
            return expr
        else:
            alg_part = rootof_reduce(expr.func(*alg))
            args.append(alg_part)
            return expr.func(*args)
    else:
        args = [rootof_reduce_deep(arg) for arg in expr.args]
        return expr.func(*args)


import doctest
doctest.testmod()
```
