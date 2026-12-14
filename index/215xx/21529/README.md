# 21529: negative base and SetExpr for exponent should given Range instead of Interval in imageset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21529](https://github.com/sympy/sympy/issues/21529) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-05-27 |
| **Updated** | 2021-05-28 |

## Body

```python
>>> from sympy.sets.setexpr import SetExpr
>>> (-1)**SetExpr(Interval(-2,-1))
SetExpr(ImageSet(Lambda(_d, (-1)**_d), Interval(-2, -1)))
```
Since negative bases are only real for integer exponents, the `Interval(-2, -1)` should be replaced with `Range(-2, 0)`.

cf https://github.com/sympy/sympy/pull/21516#pullrequestreview-669803333
