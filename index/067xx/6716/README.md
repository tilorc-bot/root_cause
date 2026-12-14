# 6716: Impossible to work with floating point numbers in the geometry module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6716](https://github.com/sympy/sympy/issues/6716) |
| **State** | open |
| **Labels** | `Bug`, `floats`, `geometry`, `imported` |
| **Opened** | 2013-02-06 |
| **Updated** | 2021-11-19 |

## Body

```
In [25]: r = Ray(Point(-2.1, 3.1), Point(3.1, 1.1))

In [26]: >>> e2 = Ellipse(Point(3.1, 1.1), hradius=3.1, eccentricity=0.8)

In [27]: e2.intersection(r)
Out[27]:
[Point(-260000000*sqrt(1102760755899847)/3308282267699541 + 31/10, 100000000*sqrt(1102760755899847)/3308282267699541 + 11/10), Point(260000000*sqrt(1102760
755899847)/3308282267699541 + 31/10, -100000000*sqrt(1102760755899847)/3308282267699541 + 11/10)]
```
Notice how all the floating point numbers were converted to rational somewhere, leading to very big numbers.

Original issue for #6716: http://code.google.com/p/sympy/issues/detail?id=3617
Original author: https://code.google.com/u/asmeurer@gmail.com/

