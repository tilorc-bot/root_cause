# 5528: add quantities support to lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5528](https://github.com/sympy/sympy/issues/5528) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.units`, `utilities.lambdify` |
| **Opened** | 2011-05-27 |
| **Updated** | 2026-05-01 |

## Body

lambdify function does not work with sympy.physics.units:
```
In [6]: expr = 2*units.A*a
In [7]: f = lambdify((a,), expr, ["numpy"])
In [8]: print f(0)
NameError: global name 'A' is not defined
```
This is because there is no way to translate (undefined) variable representing units to numpy. Nevertheless python provides module defining units which work well with numpy arrays: quantities ( http://packages.python.org/quantities/user/tutorial.html ). Currently quantities are not supported by lambdify:
```
In [9]: f = lambdify((a,), expr, ["numpy", "quantities"])
NameError: This module can't be used for lambdification.
```
However, it is possible to add the support using dictionaries:
```
In [13]: f = lambdify((a,), expr, {"A":quantities.A})
In [15]: f(1)
Out[15]: array(2.0) * A
```
It would be much easier if quantities module was supported and could be use as in In[9]. Since for most sympy units there is one to one mapping to quantities, it should be easy to implement it. This feature would be useful for users doing symbolical calculations in sympy and numerical evaluations with numpy.

Original issue for #5528: http://code.google.com/p/sympy/issues/detail?id=2429
Original author: https://code.google.com/u/Bartosz.Telenczuk/

