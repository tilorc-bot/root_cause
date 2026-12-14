# 16754: dimensional test of derived dimensions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16754](https://github.com/sympy/sympy/issues/16754) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2019-04-29 |
| **Updated** | 2020-10-19 |

## Body

The below should not give an error, as the dimensions of energy are compatible with `mass * length ** 2 / second ** 2`:
```python
from sympy import S, exp
from sympy.physics.units import energy, length, mass, time, Quantity
u = Quantity("u")
v = Quantity("v")
u.set_dimension(energy)
v.set_dimension(mass*length**2/time**2)
Quantity._collect_factor_and_dimension(1 - (u/v))
```
returns 
`ValueError: Dimension of "-u/v" is energy*time**2/(length**2*mass), but it should be 1`
