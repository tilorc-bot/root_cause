# 30158: Poly.invert incorrectly raises NotInvertible over a fraction field whose constants are an AlgebraicField

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30158](https://github.com/sympy/sympy/issues/30158) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-07-28 |
| **Updated** | 2026-07-29 |

## Body

Consider:
```python
from sympy import Poly, invert, sqrt, symbols
from sympy.polys.domains import QQ

x, t = symbols("x t")

C = QQ.algebraic_field(sqrt(2))
K = C.frac_field(x)

f = Poly(sqrt(2) * t, t, domain=K)
g = Poly(t + 1, t, domain=K)

print("gcd:", f.gcd(g))
print("gcdex:", f.gcdex(g))
print("inverse:", invert(f, g))
```

This will fail with an erroneous `NotInvertible: zero divisor` for `invert(f, g)` despite there being an inverse; `f` and `g` are easily inspected to be coprime.

The problem is due to the insertion of `K`. If you remove that, it'll work.

From some basic debugging it seems that FracElement doesn't reduce `sqrt(2)/sqrt(2)` to `1/1` so the equality comparison to `K.one` will fail. Perhaps this is due to some sort of missing normalization when there's a fraction field in the way.


