# 6414: In meijerint_definite, the result depends on the order of points in innermost

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6414](https://github.com/sympy/sympy/issues/6414) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-07-01 |
| **Updated** | 2021-11-19 |

## Body

The problem occurs around sympy/integrals/meijerint.py:1631, in meijerint_definite.  Depending on how the elements appear in innermost, the result of integration may be either very simple or very complex, but simplifiable to the simple result.

For an example refer to the sympy/integrals/tests/test_meijerint.py:322, in test_probability:

integrate(x*normal(x, mu1, sigma1), (x, -oo, oo), meijerg=True)

For this integral, innermost includes mu1 and 0, and, depending on whether meijerint_definite gets to 0 first or not, the result of the integral is either mu1 or a very complex expression which simplify()'s to mu1.

This is currently worked around by sorting innermost with default_sort_key in reverse order.  I have no particular explanation why it is the reverse order that works better.

Original issue for #6414: http://code.google.com/p/sympy/issues/detail?id=3315
Original author: https://code.google.com/u/113563971733801156517/

