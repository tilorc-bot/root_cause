# 21407: SetExpr/AccumBounds compute powers of the same

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21407](https://github.com/sympy/sympy/issues/21407) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-04-30 |
| **Updated** | 2021-06-13 |

## Body

There is no handling of `other` being an AccumBounds so the default of (-oo,oo) is returned for 
```python
>>> AccumBounds(1,2)**AccumBounds(1,3)
AccumBounds(-oo, oo)  <-- should be (1, 8)?
```
When trying this with SetExpr I am not sure how to get the max or min and `inf` and `sup` don't work:
```python
>>> SetExpr(Interval(1,2))**SetExpr(Interval(2,3))
SetExpr(ImageSet(Lambda((x, y), x**y), Interval(1, 2), Interval(2, 3)))
```

