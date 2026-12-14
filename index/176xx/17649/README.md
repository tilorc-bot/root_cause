# 17649: Should sympify(rational=True) with non-string inputs produce a Rational?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17649](https://github.com/sympy/sympy/issues/17649) |
| **State** | open |
| **Labels** | `Needs Decision`, `core.sympify` |
| **Opened** | 2019-09-24 |
| **Updated** | 2019-09-24 |

## Body

`sympify(rational=True)` currently only works on strings, but I wonder if it work for other numeric types as well. 

```py
>>> sympify('0.1', rational=True)
1/10
>>> import decimal
>>> sympify(decimal.Decimal('0.1'), rational=True)
0.100000000000000
>>> type(sympify(decimal.Decimal('0.1'), rational=True))
<class 'sympy.core.numbers.Float'>
>>> sympify(0.1, rational=True)
0.100000000000000
```

I'm actually unsure about this, whether it should work for any input, or only strings. Obviously, the decimal example would produce 1/10, but last case would produce 3602879701896397/36028797018963968 == Rational(0.1).
