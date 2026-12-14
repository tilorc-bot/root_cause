# 26639: Symbolic specifying of locations that are "just" before or "just" after another location. 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26639](https://github.com/sympy/sympy/issues/26639) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2024-05-30 |
| **Updated** | 2025-09-10 |

## Body

In this Issue the code of PR #26594 is used.

In continuum mechancics it can be usefull to be able to specify if a location is "just" before or "just" after another location. This can be done numerically by adding $0.01$ to a location. For example if a user wants to place a moment load "just" after a hinge at location $x = 5$, they can do this by adding a moment load at location $x = 5.01$.

This works fine for numeric examples, but not for symbolic ones. If a hinge is located at $x = \frac{L}{2}$, with $L$ the lenght of the beam, a user cannot specify a moment load at location $x = \frac{L}{2} + 0.01$. This results in incorrect outputs (see example 2). Even if this would work this would not be ideal, because the $0.01$ would end up in all symbolic answers. 

It would be much nicer if there was an option to specify symbolically that an item is placed at a location "just" before or "just" after another location. For example by using **"-"** or **"+"** in the location parameter. On paper this can already be done by writing the location as $\frac{L}{2}^-$ or  $\frac{L}{2}^+$. 

**Example 1**
An example where this would be usefull is if I wanted to add a hinge "just" before fixed support.  This is physically possible and should be solvable by the Beam module. 
![image](https://github.com/sympy/sympy/assets/168417631/34f76e49-d7e5-4159-b276-e5e1ff2bb38d)

The code would look like:
```
from sympy.physics.continuum_mechanics.beam import Beam
from sympy import Symbol

L = Symbol('L', positive='true')
F = Symbol('F')
E = Symbol('E')
I = Symbol('I')
b = Beam(L, E, I)
r0 = b.apply_support(0, type="pin")
rL, mL = b.apply_support(L, type="fixed")
b.apply_load(F, L/2, -1)
b.apply_rotation_hinge(L)
b.solve_for_reaction_loads(r0, rL, mL)
b.reaction_loads
``` 
```
{R_0: -3*E*I*P_L/L**2 - 5*F/16,
 R_L: 3*E*I*P_L/L**2 - 11*F/16,
 M_L: 3*E*I*P_L/L - 3*F*L/16}
```

This (probably) happens because in the code the support is placed before the hinge. something like this: 
![image](https://github.com/sympy/sympy/assets/168417631/efc3152e-ea78-4bad-a543-398ccf2540d2)
Which can't be solved for P_L (the rotation in the hinge). In the ideal situation it would be possible to use the line `b.apply_rotation_hinge(L, "-"). Which would place the hinge just before the fixed support. 
\
\
\
**Example 2**
Another example of this is visible when trying to place a moment load just after a hinge. Like this:
![image](https://github.com/sympy/sympy/assets/168417631/d1281307-3eb8-41e6-9c8e-688276d6b515)
When placing it on top of each other (which should not be possible!) the code places the load in front of the hinge. 
```
L = Symbol('L', positive='true')
M = Symbol('M')
E = Symbol('E')
I = Symbol('I')
b = Beam(L, E, I)
r0 = b.apply_support(0, type="pin")
rL, mL = b.apply_support(L, type="fixed")
b.apply_load(M, (L/2), -2)
b.apply_rotation_hinge(L/2)
b.solve_for_reaction_loads(r0, rL, mL)
b.reaction_loads
```
```
{R_0: -2*M/L, R_L: 2*M/L, M_L: M}
```
Using the $+0.01$ in the line for the load: `b.apply_load(M, (L/2)+0.01, -2)` outputs `{R_0: 0, R_L: 0, M_L: 0}`. Which is also incorrect. 


**Conclusion**
This problem can be fixed by adding the possibility to specify **"+"** or **"-"**  when inputting a location. This will determine whether an item is placed "just" before or "just" after another item. 



_As this is for a school project I will tag my supervisors: @Tom-van-Woudenberg and @moorepants_
