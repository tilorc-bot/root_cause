# 5520: python(expr) issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5520](https://github.com/sympy/sympy/issues/5520) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-05-25 |
| **Updated** | 2021-11-19 |

## Body

```
h[6] >>> print python(Eq(a,b))
    a = Symbol('a')
    b = Symbol('b')
    e = a == b

But a == b is a bool (False). Should that have been

    e = Equality(a, b)

Also 
    >>> print python(sqrt(x))
    x = Symbol('x')
    e = x**(Rational(1, 2))

could print

    e = sqrt(x)

since sqrt is synonymous with **Rational(1, 2) but shorter.
```

Original issue for #5520: http://code.google.com/p/sympy/issues/detail?id=2421
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

