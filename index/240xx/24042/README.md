# 24042: Limit with SingularityFunction takes forever

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24042](https://github.com/sympy/sympy/issues/24042) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2022-09-10 |
| **Updated** | 2022-09-22 |

## Body

(Sympy 1.11.1)

I'm playing with the `Beam` class from the `sympy.physics.continuum_mechanics` module. I'm attempting to solve a simple beam with symbolic length and loads:

```python
from sympy import *
from sympy.physics.continuum_mechanics import Beam

E, I, L, P = symbols('E, I, L, P')
R1, R2 = symbols('R1, R2')
b = Beam(L, E, I)
b.apply_load(R1, 0, -1)
b.apply_load(R2, L, -1)
b.apply_load(-P, L/4, -1)
b.bc_deflection = [(0, 0), (L, 0)]
# NOTE: the computation takes forever
b.solve_for_reaction_loads(R1, R2)
```

Digging into the source code, I noticed that a few limits are computed. The following limit is causing the "very-long-time" computation:

```python
from sympy import *

P = Symbol('P')
x = Symbol('x')
L = Symbol('L')
R1 = Symbol('R1')
R2 = Symbol('R2')
expr = P*SingularityFunction(x, L/4, 1) - R1*SingularityFunction(x, 0, 1) - R2*SingularityFunction(x, L, 1)
limit(expr, x, L)
```
