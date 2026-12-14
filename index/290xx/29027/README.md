# 29027: Wrong result of `FromalPowerSeries.product`.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29027](https://github.com/sympy/sympy/issues/29027) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2026-01-27 |
| **Updated** | 2026-02-06 |

## Body

`FromalPowerSeries.product` currently ignores `ind` and `xk` which leads to wrong results as follows.

```python
import sympy as sp
from sympy.series.formal import fps

x = sp.Symbol('x')

f = fps(sp.log(1 + x))   # coefficient formula behaves like 1/k (undefined at k=0)
g = fps(sp.exp(x))

h = f.product(g, x)

print("truncate:", h.truncate(4))
print("coeff1 first 3:", h.coeff1[:3])
print("expected:", sp.series(sp.log(1 + x) * sp.exp(x), x, 0, 4))
```

    truncate: nan
    coeff1 first 3: [zoo, 1, -1/2]
    expected: x + x**2/2 + x**3/3 + O(x**4)



```python
import sympy as sp
from sympy.series.formal import fps

x = sp.Symbol('x')
a, b = sp.symbols('a b')

f = fps(a*sp.exp(x), x)
g = fps(b*sp.exp(x), x)

h = f.product(g)

poly_h = h.polynomial(5).expand()
poly_expected = (a*b*sp.exp(2*x)).series(x, 0, 5).removeO().expand()

print(sp.simplify(poly_h - poly_expected))

```

    a*(-2*b*x**4 - 4*b*x**3 - 6*b*x**2 - 6*b*x - 3*b + 2*x**4 + 4*x**3 + 6*x**2 + 6*x + 3)/3


