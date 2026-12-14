# 13050: degree of number that is hidden zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13050](https://github.com/sympy/sympy/issues/13050) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-07-27 |
| **Updated** | 2019-03-05 |

## Body

I'm not sure why it is important that `degree(Poly(0, x), x)` be `-oo` but `degree(Poly(1, x), x)` be 0 but I suppose there is some rationale. If there is, then more care should be taken to handle cases where a number is not known to be 0 or not:

```
>>> p = cos(1)**2+sin(1)**2-1
>>> Poly(p, x).degree()
0
>>> Poly(0, x).degree()
-oo
```

Perhaps this should be returned instead: `Piecewise((-oo, Eq(-1 + cos(1)**2 + sin(1)**2, 0)), (0, True))`
