# 16939: sympy.simplify crashes when units are involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16939](https://github.com/sympy/sympy/issues/16939) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2019-06-01 |
| **Updated** | 2019-06-02 |

## Body

long story short:

This Program crashes:
```
import sympy
import sympy.physics
expr = sympy.Eq(sympy.symbols("A"), sympy.Mul(sympy.symbols("B"), sympy.symbols("C")))
sympy.simplify(  expr.subs("B", sympy.physics.units.coulomb)  )
```

This Program also crashes:
```
import sympy
import sympy.physics
expr = sympy.Eq(sympy.symbols("A"), sympy.Mul(sympy.symbols("B"), sympy.symbols("T")))
sympy.simplify(  expr.subs("B", sympy.physics.units.tesla)  )
```
sympy.\_\_version\_\_ is '1.3' and sys.version is '3.5.2 (default, Nov 12 2018, 13:43:14) \n[GCC 5.4.0 20160609]'
