# 25341: CoercionFailed on eq: 2*sqrt(x)/(x + 1)**2 - 1/(sqrt(x)*(x + 1)) - 1/(4*x**(3/2)))/(x + 1) = 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25341](https://github.com/sympy/sympy/issues/25341) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2023-07-08 |
| **Updated** | 2026-07-15 |

## Body

```python
from sympy import Eq, Rational, sqrt
from sympy.abc import x


eq = Eq((2*sqrt(x)/(x + 1)**2 - 1/(sqrt(x)*(x + 1)) - 1/(4*x**(Rational(3, 2))))/(x + 1), 0)

eq.simplify()
```

The error:
```
Traceback (most recent call last):
  File "test_equation.py", line 7, in <module>
    eq.simplify()
  File "/env/lib/python3.10/site-packages/sympy/core/basic.py", line 1853, in simplify
    return simplify(self, **kwargs)
  File "/env/lib/python3.10/site-packages/sympy/simplify/simplify.py", line 601, in simplify
    return _eval_simplify(**kwargs)
  File "/env/lib/python3.10/site-packages/sympy/core/relational.py", line 679, in _eval_simplify
    e = super()._eval_simplify(**kwargs)
  File "/env/lib/python3.10/site-packages/sympy/core/relational.py", line 456, in _eval_simplify
    p = poly(dif, x)
  File "/env/lib/python3.10/site-packages/sympy/polys/polytools.py", line 7388, in poly
    return _poly(expr, opt)
  File "/env/lib/python3.10/site-packages/sympy/polys/polytools.py", line 7334, in _poly
    poly_factors.append(_poly(factor, opt))
  File "/env/lib/python3.10/site-packages/sympy/polys/polytools.py", line 7354, in _poly
    product = product.mul(factor)
  File "/env/lib/python3.10/site-packages/sympy/polys/polytools.py", line 1507, in mul
    return f.mul_ground(g)
  File "/env/lib/python3.10/site-packages/sympy/polys/polytools.py", line 1324, in mul_ground
    result = f.rep.mul_ground(coeff)
  File "/env/lib/python3.10/site-packages/sympy/polys/polyclasses.py", line 426, in mul_ground
    return f.per(dmp_mul_ground(f.rep, f.dom.convert(c), f.lev, f.dom))
  File "/env/lib/python3.10/site-packages/sympy/polys/domains/domain.py", line 451, in convert
    return self.from_sympy(element)
  File "/env/lib/python3.10/site-packages/sympy/polys/domains/integerring.py", line 64, in from_sympy
    raise CoercionFailed("expected an integer, got %s" % a)
sympy.polys.polyerrors.CoercionFailed: expected an integer, got -1/4

```
