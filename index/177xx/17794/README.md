# 17794: Should subs match bound dummy variables?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17794](https://github.com/sympy/sympy/issues/17794) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-10-24 |
| **Updated** | 2020-05-07 |

## Body

Using subs for expressions with different dummy variables means that the substitution doesn't happen:
```julia
In [19]: xi1 = Dummy('xi')

In [20]: xi2 = Dummy('xi')

In [21]: expr1 = Subs(f(xi1).diff(xi1), xi1, y)

In [22]: expr2 = Subs(f(xi2).diff(xi2), xi2, y)

In [23]: expr1
Out[23]: 
⎛d       ⎞│   
⎜──(f(ξ))⎟│   
⎝dξ      ⎠│ξ=y

In [25]: expr1.subs(expr2, 0)
Out[25]: 
⎛d       ⎞│   
⎜──(f(ξ))⎟│   
⎝dξ      ⎠│ξ=y

In [26]: expr1.doit().subs(expr2.doit(), 0)
Out[26]: 0
```
In fact we even have:
```julia
In [24]: expr1.subs(expr1, 0)
Out[24]: 
⎛d       ⎞│   
⎜──(f(ξ))⎟│   
⎝dξ      ⎠│ξ=y
```
Should subs be cleverer about bound variables when matching expressions to substitute? Or is this just another example of why it's a bad idea to substitute for expressions?

This is the cause of the following no-cache test failure:
```console
$ SYMPY_USE_CACHE="no" pytest sympy/diffgeom/tests/test_diffgeom.py -k test_covar_deriv
========================================== test session starts ==========================================
platform linux -- Python 3.6.3, pytest-5.0.1, py-1.8.0, pluggy-0.12.0
architecture: 64-bit
cache:        no
ground types: gmpy 2.0.8

rootdir: /space/enojb/sympy/sympy.git, inifile: pytest.ini
plugins: forked-1.0.2, xdist-1.29.0, instafail-0.4.1
collected 12 items / 11 deselected / 1 selected                                                         

sympy/diffgeom/tests/test_diffgeom.py F                                                           [100%]

=============================================== FAILURES ================================================
___________________________________________ test_covar_deriv ____________________________________________

    def test_covar_deriv():
        ch = metric_to_Christoffel_2nd(TP(R2.dx, R2.dx) + TP(R2.dy, R2.dy))
        cvd = BaseCovarDerivativeOp(R2_r, 0, ch)
        assert cvd(R2.x) == 1
        # This line fails if the cache is disabled:
>       assert cvd(R2.x*R2.e_x) == R2.e_x
E       assert x*Subs(Derivative(_#_0(_xi), _xi), _xi, x) + e_x == e_x
E        +  where x*Subs(Derivative(_#_0(_xi), _xi), _xi, x) + e_x = BaseCovarDerivativeOp(CoordSystem(rectangular, Patch(origin, Manifold(R**2, 2)), (x, y)), 0, [[[0, 0], [0, 0]], [[0, 0], [0, 0]]])((x * e_x))
E        +    where x = Manifold(R**2, 2).x
E        +    and   e_x = Manifold(R**2, 2).e_x
E        +  and   e_x = Manifold(R**2, 2).e_x

sympy/diffgeom/tests/test_diffgeom.py:118: AssertionError
                                            DO *NOT* COMMIT!                                            
================================ 1 failed, 11 deselected in 1.35 seconds ================================
```
