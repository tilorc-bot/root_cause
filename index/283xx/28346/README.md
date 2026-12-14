# 28346: misleading error for solve_for_reaction_loads in beam module for inconsistent systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28346](https://github.com/sympy/sympy/issues/28346) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-08-26 |
| **Updated** | 2026-03-06 |

## Body

when the system is inconsistent or symbolic equations contradict each other the solve_for_reaction_loads fails and leads to key index errors which is confusing and not user friendly
The below problems shows the result

**Problem 1 is a symbolic problem**
```

E, I, P = Symbol('E'), Symbol('I'), Symbol('P')
b = Beam(10, E, I)
r1 = b.apply_support(0, 'pin')
r2 = b.apply_support(10, 'roller')
b.apply_rotation_hinge(4)
b.apply_load(-P, 4, -1)

b.solve_for_reaction_loads(r1, r2)
print(b.reaction_loads)
```
Output
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
Cell In[2], line 9
      7 b.apply_load(-P, 4, -1)
 
----> 9 b.solve_for_reaction_loads(r1, r2)
     10 print(b.reaction_loads)

File c:\Users\saiba\AppData\Local\Programs\Python\Python313\Lib\site-packages\sympy\physics\continuum_mechanics\beam.py:977, in Beam.solve_for_reaction_loads(self, *reactions)
    974     eqs = deflection_curve.subs(x, position) - value
    975     deflection_eqs.append(eqs)
--> 977 solution = list((linsolve([shear_curve, moment_curve] + shear_force_eqs + bending_moment_eqs + slope_eqs
    978                     + deflection_eqs, (C3, C4) + reactions + rotation_jumps + deflection_jumps).args)[0])
    979 reaction_index = 2+len(reactions)
    980 rotation_index = reaction_index + len(rotation_jumps)

IndexError: tuple index out of range

**Problem2 is numerical problem**
```
E, I = Symbol('E'), Symbol('I')
b = Beam(10, E, I)
R1=b.apply_support(0,'pin')
b.apply_load(10, 10, -1)
b.solve_for_reaction_loads(R1)
```
output
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
Cell In[4], line 7
      5 b.apply_load(10, 10, -1)
----> 7 b.solve_for_reaction_loads(R1)

File c:\Users\saiba\AppData\Local\Programs\Python\Python313\Lib\site-packages\sympy\physics\continuum_mechanics\beam.py:977, in Beam.solve_for_reaction_loads(self, *reactions)
    974     eqs = deflection_curve.subs(x, position) - value
    975     deflection_eqs.append(eqs)
--> 977 solution = list((linsolve([shear_curve, moment_curve] + shear_force_eqs + bending_moment_eqs + slope_eqs
    978                     + deflection_eqs, (C3, C4) + reactions + rotation_jumps + deflection_jumps).args)[0])
    979 reaction_index = 2+len(reactions)
    980 rotation_index = reaction_index + len(rotation_jumps)

IndexError: tuple index out of range

From a bit of research it is understood that the linsolve returns no sultion for inconsistent systems and accesing solution from empty list is leading to key index error 

solution = list((linsolve([shear_curve, moment_curve] + shear_force_eqs + bending_moment_eqs + slope_eqs
                   + deflection_eqs, (C3, C4) + reactions + rotation_jumps + deflection_jumps).args)[0])
