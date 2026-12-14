# 19451: CoordSystem's scalars needs assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19451](https://github.com/sympy/sympy/issues/19451) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2020-05-28 |
| **Updated** | 2020-06-09 |

## Body

`CoordSystem` in `diffgeom` module has `_dummies` attribute, which represents its base scalars. However, these symbols does not have any assumptions.

```python
>>> from sympy.diffgeom.rn import R2_r, R2_p
>>> R2_r._dummies[0].is_real    # Cartesian's x should be real, but None returned
>>> R2_p._dummies[0].is_nonnegative    # Polar's r should be nonnegative, but None returned
```

I have an idea of solving this:  
First, Instead of `Dummy`, introduce `BaseScalar` class (subclass of `Symbol`) and use these as scalar symbols. (Its class name is tentative)  
Second, make `Symbol`s with assumptions passed to `CoordSystem`, which are converted to `BaseScalar` and stored.

```python
>>> from sympy.diffgeom import *
>>> from sympy.diffgeom import R2_origin
>>> x,y = symbols('x y', real=True)
>>> r, theta = symbols('x theta', nonnegative=True)
>>> Car = CoordSystem('Car', R2_origin, [x, y])
>>> Pol = CoordSystem('Pol', R2_origin, [r, theta])

>>> Car.symbols
(x, y)
>>> Car.symbols[0].func
ScalarSymbol
>>> Car.symbols[0].is_real
True

>>> Pol.symbols
(r, theta)
>>> Pol.symbols[0].is_nonnegative
True
```
