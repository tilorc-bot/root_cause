# 23020: RR domain causes loss of precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23020](https://github.com/sympy/sympy/issues/23020) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-02-05 |
| **Updated** | 2022-02-05 |

## Body

```python
>>> z = (cos(1)**2+sin(1)**2-1).n()  # a precisionless 0
>>> Poly(2*x + z)
Poly(2.0*x - 4.0e-124, x, domain='RR')
>>> srepr(Poly(2*x + (cos(1)**2+sin(1)**2-1).n()))
Poly(Add(Mul(Float('2.0', precision=7), Symbol('x')), Float('-3.782e-124', precision=7)))
```
The `_prec=1` value of `z` caused the coefficient on x to be computed to low precision, too. It should have left the Integer alone. If it must, however, make the coefficient a Float then it should use `max([i._prec for i in expr.atoms(Float)]+[53])`. 

I believe the pertinent location for this change are in `construct_domain` where `max_prec = max(...) or 53` appears (twice). It also occurs with the CC domain as I recall.

