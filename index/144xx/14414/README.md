# 14414: Should QQ[x, y, ...] syntax be removed?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14414](https://github.com/sympy/sympy/issues/14414) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-07 |
| **Updated** | 2019-02-26 |

## Body

That's a syntactic sugar for ``QQ.poly_ring(x, y, ...)``.  Clearly, it's coming from standard mathematical notation, but I doubt that this syntax is pythonic.

For more fun, ``__call__`` overridden to create elements of the domain, not construct field of fractions (with ``.frac_field()``), as you might guess from the above example with rings.

