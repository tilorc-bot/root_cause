# 13460: Integration of certain cubic rational functions is incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13460](https://github.com/sympy/sympy/issues/13460) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2017-10-15 |
| **Updated** | 2019-02-28 |

## Body

    >>> from sympy import *
    >>> import mpmath
    >>> x = Symbol('x')
    >>> a, b = 2, 3
    >>> n1 = N(integrate(1/(-28*x**3 - 46*x**2 - 25*x - 10), [x, a, b]))
    >>> n2 = mpmath.quad(lambda x: 1/(-28*x**3 - 46*x**2 - 25*x - 10), [a, b])
    >>> print(abs(n1 - n2))
    0.00836361801336797

More examples: `1/(40*x**3 + 34*x**2 - 30*x - 28)`, `1/(-(x**3) - 15*x**2 + 17*x - 18)`, `1/(-(x**3) - 15*x**2 + 23*x + 40)`.

I've verified the numerical result with other tools, so I'm pretty sure the error isn't in mpmath.

