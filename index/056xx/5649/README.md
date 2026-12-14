# 5649: Bug with AlgebraicNumber.__eq__

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5649](https://github.com/sympy/sympy/issues/5649) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-07-07 |
| **Updated** | 2021-11-19 |

## Body

```
This came up at https://github.com/sympy/sympy/pull/480 .  There is a bug with AlgebraicNumber.__eq__.  First, it assumes that the `other` term is an Expr object.

Second, this does not work

In [2]: AlgebraicNumber(1) == S(1)
Out[2]: False

Even though we usually get

In [10]: AlgebraicNumber(sqrt(2)) == sqrt(2)
Out[10]: True

It's because

In [13]: AlgebraicNumber(1)
Out[13]: 1

In [14]: to_number_field(1, AlgebraicNumber(1))
Out[14]: 1

In [15]: AlgebraicNumber(1).rep
Out[15]: DMP([mpq(1,1), mpq(0,1)], QQ)

In [16]: to_number_field(1, AlgebraicNumber(1)).rep
Out[16]: DMP([mpq(1,1)], QQ)

And AlgebraicNumber.__eq__ compares the rep values.
```

Original issue for #5649: http://code.google.com/p/sympy/issues/detail?id=2550
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

