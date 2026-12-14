# 14210: Sympy support sorting for complex algebraic numbers (via ANP)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14210](https://github.com/sympy/sympy/issues/14210) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-14 |
| **Updated** | 2019-02-26 |

## Body

Take gaussian integers, as an example:
```
In [3]: G = ZZ.algebraic_field(I)

In [4]: G.from_sympy(I)
Out[4]: ANP([mpq(1,1), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(1,1)], QQ)

In [5]: G.from_sympy(I + 1)
Out[5]: ANP([mpq(1,1), mpq(1,1)], [mpq(1,1), mpq(0,1), mpq(1,1)], QQ)

In [6]: _4 > _5
Out[6]: False

In [7]: _4 < _5
Out[7]: True
```

Probably, comparison operators should be reserved for mathematical ordering (if it does make sense, e.g. for numbers in ``ZZ.algebraic_field(sqrt(2))``).

Perhaps, same is valid for comparison of PolyElement's.
