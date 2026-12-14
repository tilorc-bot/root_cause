# 24289: Piecewise fails with unevaluated relational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24289](https://github.com/sympy/sympy/issues/24289) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `unevaluated` |
| **Opened** | 2022-11-20 |
| **Updated** | 2022-11-26 |

## Body

```python
In [17]: Piecewise((1, Lt(1, 2, evaluate=False)), (2, True))
---------------------------------------------------------------------------
TypeError: Invalid comparison of non-real zoo
```
This is dues to the `_canonical_coeff` function somehow making incorrect presumptions about the relational:
```
ipdb> ll
     46 def _canonical_coeff(rel):
     47     # return -2*x + 1 < 0 as x > 1/2
     48     # XXX make this part of Relational.canonical?
     49     rel = rel.canonical
     50     if not rel.is_Relational or rel.rhs.is_Boolean:
     51         return rel  # Eq(x, True)
     52     b, l = rel.lhs.as_coeff_Add(rational=True)
     53     m, lhs = l.as_coeff_Mul(rational=True)
     54     rhs = (rel.rhs - b)/m
     55     if m < 0:
     56         return rel.reversed.func(lhs, rhs)
---> 57     return rel.func(lhs, rhs)
     58 

ipdb> p m
0
ipdb> p rhs
zoo
```
