# 22443: continuum_mechanics: Beam.deflection() fails for indeterminate problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22443](https://github.com/sympy/sympy/issues/22443) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2021-11-08 |
| **Updated** | 2022-01-31 |

## Body

When trying to solve the following system with an indeterminacy of 1 an error is issued when calculating the beams `deflection()`. However, all other quantities (`reaction_loads`, `shear_force`, `bending_moment`) can be calculated.

```python
from sympy.physics.continuum_mechanics.beam import Beam
from sympy import symbols
    
b = Beam(length=10000.,
         elastic_modulus=210000,
         second_moment=7.3808551e+07)

# Restrict 3 DOF
b.apply_support(loc=7000., type='roller')
b.apply_support(loc=0., type='pin')

# Add 4th boundary condition
R_NH = symbols('R_NH')
b.apply_load(R_NH, 5000., -1)
b.bc_deflection.append((5000., 0))

# Add point load
b.apply_load(32000., 4000., -1)

# The following works:
b.solve_for_reaction_loads(*(i[0] for i in b.applied_loads))
b.shear_force()
b.plot_shear_force()
b.bending_moment()
b.plot_bending_moment()

# Computation of deflection causes an error:
b.deflection()
```

### Traceback:
```python

>>> File "\sympy\physics\continuum_mechanics\beam.py", line 1220, in deflection
>>>    deflection_curve = deflection_curve.subs({C3: constants[0][0], C4: constants[0][1]})

>>> IndexError: list index out of range
```

