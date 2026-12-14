# 14596: Another bug in solve() with quantities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14596](https://github.com/sympy/sympy/issues/14596) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2018-04-03 |
| **Updated** | 2019-04-29 |

## Body

This works as expected:
```python
from sympy import Eq, solve, symbols
H_u, Q_d = symbols('H_u Q_d')
solve(Eq(-H_u - Q_d, Q_d), Q_d)
```
returns:
> [-H_u/2]

However, if I use quantities instead of symbols:
```python
from sympy import Eq, solve
from sympy.physics.units import Quantity, energy, length, time, mass, joule, kelvin, kilogram, length, meter, second

H_u = Quantity('H_u')
H_u.set_scale_factor(joule/meter**2/second)
H_u.set_dimension(energy/length**2/time)

Q_d = Quantity('Q_d')
Q_d.set_scale_factor(joule/meter**2/second)
Q_d.set_dimension(energy/length**2/time)

solve(Eq(-H_u - Q_d, Q_d), Q_d)
```
returns:
> False
Does anyone have an idea what might be going on?
