# 21162: Problem with Beam module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21162](https://github.com/sympy/sympy/issues/21162) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2021-03-24 |
| **Updated** | 2024-03-19 |

## Body

`b.slope() and b.deflection()` do not work properly when applying a load that start/ends with a decimal point:

`b.apply_load(-1, 15.25, 2,24.25)` doesnt work
`b.apply_load(-1, 15, 2,24)` works fine

```
from sympy import *
x, y, z = symbols('x y z')
E, I = symbols('E, I')

from sympy.physics.continuum_mechanics.beam import Beam
b = Beam(27, E, I)

#Loads
b.apply_load(-1, 15.25, 2,24.25)


#Supports
R_0, R_9, R_18 = symbols('R_0, R_9, R_18')
b.apply_support(0, type='pin')
b.apply_support(9, type='pin')
b.apply_support(18, type='pin')

b.solve_for_reaction_loads(R_0, R_9, R_18)

p = b.draw()
p.show()
b.load
b.slope()
```

output: 
![image](https://user-images.githubusercontent.com/20515377/112393183-f7151a00-8cfa-11eb-9daf-433ae5864f5a.png)



