# 14833: coeff() returns incorrect results for non-commutative symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14833](https://github.com/sympy/sympy/issues/14833) |
| **State** | open |
| **Labels** | `NonCommutative`, `Wrong Result` |
| **Opened** | 2018-06-24 |
| **Updated** | 2018-07-18 |

## Body

It seems that `coeff()` needs some additional logic to treat non-commutative symbols.
Maybe, some kind of option to return only commutative coeffs, if I want only the coef of `a` and not `a * b` or whatever.
Or this can be overcome by non-commutative support in `Poly()`, that would be great.
```python
from sympy import *

a, b = symbols('a b', commutative=False)
x, y, z = symbols('x y z', commutative=True)
expr = x * a + y * b + z * a * b
# for some reason it's 0, but it's definitely not:
print(expr.coeff(a))
# >>> 0
# substract the product, and now it's fine
print((expr-z*a*b).coeff(a))
# >>> x
```
Compare with commutative case
```python
a, b = symbols('a b', commutative=True)
x, y, z = symbols('x y z', commutative=True)
expr = x * a + y * b + z * a * b
print(expr.coeff(a))
# >>> b*z + x
print((expr-z*a*b).coeff(a))
# >>> x
```
