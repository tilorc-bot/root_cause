# 12531: cancel does not return expanded form

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12531](https://github.com/sympy/sympy/issues/12531) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-04-11 |
| **Updated** | 2019-03-10 |

## Body

Reported from https://github.com/sympy/sympy/pull/12521#issuecomment-293383666:

```py
>>> cancel((x**4/24 - x*(x**3/24 + S(7)/8) + 13*x/12)/(-(-x**3/6 + S(1)/2)*(x**4/24 + 13*x/12) +
 (x**3/24 + S(7)/8)*(-x**4/6 - x/3)))
30/((x**3 - 3)*(x**3 + 26) - (x**3 + 2)*(x**3 + 21))
```

The numerator and denominator in the result should expanded completely, to -1/4.
