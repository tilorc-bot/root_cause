# 24171: Difference between round(Float) and round(float)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24171](https://github.com/sympy/sympy/issues/24171) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2022-10-25 |
| **Updated** | 2022-10-27 |

## Body

Have a look at this
``` python
In [19]: from sympy import Rational
    ...: from decimal import Decimal
    ...: from fractions import Fraction
    ...: 
    ...: qd = Rational(73, 25)
    ...: print(qd, qd.n())
    ...: for i in range(5):
    ...:     print(round(qd, i), "%.4f"%round(qd, i), "%.4f"%round(qd.n(), i))
    ...: print("%.4f"%round(2.92, 1))
    ...: print("%.4f"%round(Fraction(73,25), 1))
    ...: print("%.4f"%round(Decimal('2.92'), 1))
73/25 2.92000000000000
3.00000000000000 3.0000 3.0000
2.9 2.8984 2.8984
2.92 2.9199 2.9199
2.920 2.9200 2.9200
2.9200 2.9200 2.9200
2.9000
2.9000
2.9000

In [20]: print(__version__)
1.11.1

In [21]: 
```
---
IPython is 8.5.0, Python is 3.9.14, on Suse "Tumbleweed".
