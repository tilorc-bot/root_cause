# 23022: make a simple function for retrieving dimensions from an expression with units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23022](https://github.com/sympy/sympy/issues/23022) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-02-05 |
| **Updated** | 2022-12-04 |

## Body

```python
>>> from sympy.physics.units import *
>>> pv_rt =3*atm*100*inch**3/R/(200*K)
>>> UnitSystem.get_unit_system("SI").get_dimensional_expr(pv_rt)
                          3         
amount_of_substance*length *pressure
------------------------------------
               energy   
```
It seems like there should be a simple function like `dimensions(expr, sys="SI")` to get this information.

I also wonder if there should be some improvements to allow dimesions/units to be simplified and not just made canonical (like is done now).
```
def quantity_simplify(expr):
    """Return an equivalent expression in which prefixes are replaced
    with numerical values and all units of a given dimension are the
    unified in a canonical manner.
```
Such a function would not be trivial (since there are many ways an expression could be re-written) but it would allow something like the dimensions of `pv_rt` to be simplified to `amount_of_substance`.
