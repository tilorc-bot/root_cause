# 25714: Physics/Beam Module:  Unexpected ILD for 3 span continuous beam 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25714](https://github.com/sympy/sympy/issues/25714) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-21 |
| **Updated** | 2023-12-15 |

## Body

Hello, I am interested in using the ild_moment feature of sympy beam. The function seems to return a piecewise function.  However, it appears that only 2 subfunctions are ever returned.  But for a continuous beam with more than 2 supports, I would expect more subfunctions.

Example. 

I am trying to model a 3-span continuos beam L=30 with supports at 10m intervals. (0,10,20,30) and I am trying to determine the ILD at the midpoint of the beam (x=15).

from sympy import symbols
from sympy.physics.continuum_mechanics.beam import Beam
E, I = symbols('E, I')
R1, R2, R3, R4 = symbols('R1, R2, R3, R4')
b = Beam(30, E, I)
b.apply_load(R1, 0, -1)
b.apply_load(R2, 10, -1)
b.apply_load(R3, 20, -1)
b.apply_load(R4, 30, -1)
b.bc_deflection = [(0, 0), (10,0), (20, 0), (30,0)]
b.solve_for_ild_reactions(1, R1, R2, R3, R4)
b.solve_for_ild_moment(15, 1, R1, R2, R3, R4)
b.plot_ild_moment()
b.ild_moment

returns the following:

![image](https://github.com/sympy/sympy/assets/117104939/71600efb-5460-4e19-8dfd-5f91fba7cb8e)


But I would expect it to be more like the following:

![image](https://github.com/sympy/sympy/assets/117104939/f70dd9c9-2e3a-4a40-ba2f-4db90fe9892d)

