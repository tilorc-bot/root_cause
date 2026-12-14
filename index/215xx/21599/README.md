# 21599: sqrtdenest not able to denest a square root

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21599](https://github.com/sympy/sympy/issues/21599) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-06-11 |
| **Updated** | 2021-06-13 |

## Body

```py
>>> sqrtdenest(sqrt(19 + 3*sqrt(2) + 6*sqrt(3) - sqrt(10)))
sqrt(-sqrt(10) + 3*sqrt(2) + 6*sqrt(3) + 19)
```

The answer is `(3 - 2*sqrt(2) + sqrt(3) + sqrt(5) - sqrt(6) + sqrt(15) + sqrt(30))/2)`. Increasing the undocumented `max_iter` flag doesn't seem to do anything.

```py
>>> (sqrt(19 + 3*sqrt(2) + 6*sqrt(3) - sqrt(10))).evalf()
5.52020541939919
>>> ((3 - 2*sqrt(2) + sqrt(3) + sqrt(5) - sqrt(6) + sqrt(15) + sqrt(30))/2).evalf()
5.52020541939919
```

You can also see that they have the same minimal polynomial. Also, solve() is not able to find the roots of it in explicit form.

```py
>>> minpoly(sqrt(19 + 3*sqrt(2) + 6*sqrt(3) - sqrt(10)))
_x**8 - 12*_x**7 - 4*_x**6 + 540*_x**5 - 1706*_x**4 - 3444*_x**3 + 19260*_x**2 - 6300*_x - 31311
>>> minpoly((3 - 2*sqrt(2) + sqrt(3) + sqrt(5) - sqrt(6) + sqrt(15) + sqrt(30))/2)
_x**8 - 12*_x**7 - 4*_x**6 + 540*_x**5 - 1706*_x**4 - 3444*_x**3 + 19260*_x**2 - 6300*_x - 31311
>>> solve(minpoly((3 - 2*sqrt(2) + sqrt(3) + sqrt(5) - sqrt(6) + sqrt(15) + sqrt(30))/2))
[CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 0), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 1), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 2), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 3), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 4), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 5), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 6), CRootOf(x**8 - 12*x**7 - 4*x**6 + 540*x**5 - 1706*x**4 - 3444*x**3 + 19260*x**2 - 6300*x - 31311, 7)]
```

From https://twitter.com/realBannanna/status/1402590609182015496
