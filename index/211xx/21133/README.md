# 21133: Beam - wrong deflection sign when applying a distributed load

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21133](https://github.com/sympy/sympy/issues/21133) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2021-03-20 |
| **Updated** | 2021-05-03 |

## Body

I feel like the deflection sign is wrong when a distributed load is applied to the beam. Here are a few examples:

Example 1: Constant distributed load

```
from sympy import *
from sympy.physics.continuum_mechanics.beam import Beam

B, H, E, L = symbols("B, H, E, L")
q = symbols("q", real=True, positive=True)
I = B * H**3 / 12
d = {B: 1e-02, H: 1e-02, E: 210e09, L: 0.2, F: 100, q: 100e3}

b = Beam(L, E, I)
b.apply_load(q, 0, 0, L)
b.apply_support(0, "roller")
b.apply_support(L, "roller")
R0, RL = symbols("R_0, R_L")
b.solve_for_reaction_loads(R0, RL)
b.draw().show()
b.plot_loading_results(subs=d)
```

Example 2: linear distributed load
```
B, H, E, L = symbols("B, H, E, L")
q = symbols("q", real=True, positive=True)
I = B * H**3 / 12
d = {B: 1e-02, H: 1e-02, E: 210e09, L: 0.2, F: 100, q: 100e3}

b2 = Beam(L, E, I)
b2.apply_load(q, 0, 1, end=L)
b2.apply_support(L, "fixed")
RL, ML = symbols("R_L, M_L")
b2.solve_for_reaction_loads(RL, ML)
b2.draw().show()
b2.plot_loading_results(subs=d)
```

In both cases the deflection is positive, but it should be negative.
