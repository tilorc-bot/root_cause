# 28165: Maximum axial forces and deflections in Column module, summary important points

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28165](https://github.com/sympy/sympy/issues/28165) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-19 |
| **Updated** | 2025-06-19 |

## Body

The column module can currently establish the axial force and deflections expressions. Alongside these expressions, plots can be made to visualize their distribution. However, there is no ability to find the exact values for the forces and displacements at important points, or their maximum. 

A new function should be added to calculate the maximum forces and deflection, as is done in the beam module. An example of how the maximum moment in a beam can be calculated is as follows:

```
from sympy.physics.continuum_mechanics.beam import Beam
 from sympy import symbols
E, I = symbols('E, I')
b = Beam(10, E, I)
b.apply_load(5000, 2, -1)
p0, m0 = b.apply_support(0, type='fixed')
p8 = b.apply_support(8, type='roller')
b.apply_load(20000, 0, 0, end=8)
b.apply_load(50000, 10, -1)
b.solve_for_reaction_loads(p0, m0, p8)
b.max_bmoment()
```
(0, 233125/2)

Another function that could be added is a 'summary' of forces and deflections. This summary would look at which points along the column are of importance, the point of application of point loads and supports for example, and give values for forces and deflections at these points. 

@tom-van-woudenberg
