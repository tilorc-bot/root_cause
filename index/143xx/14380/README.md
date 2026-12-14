# 14380: AlgebraicField.numer() could return an algebraic integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14380](https://github.com/sympy/sympy/issues/14380) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-04 |
| **Updated** | 2019-02-26 |

## Body

Right now, numer() and denom() methods are copy-pasted from Ring class and not too much useful.

```
In [12]: A = QQ.algebraic_field(1/sqrt(2))

In [13]: A.ext.to_algebraic_integer()
Out[13]: √2

In [14]: A.numer(A([1, 0]))
Out[14]: ANP([1, 0], [mpq(2,1), mpq(0,1), mpq(-1,1)], QQ)

In [15]: A.denom(A([1, 0]))
Out[15]: ANP([mpq(1,1)], [mpq(2,1), mpq(0,1), mpq(-1,1)], QQ)
```

I think, it will make more sense if \_14 be sqrt(2) and \_15 is 2 (i.e. ``denom()`` will do that ``AlgebraicNumberDenominator`` Mathematica's method does).

