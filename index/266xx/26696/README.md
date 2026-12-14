# 26696: Singularity Functions that never return infinity for mechanics application

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26696](https://github.com/sympy/sympy/issues/26696) |
| **State** | open |
| **Labels** | `functions`, `physics.continuum_mechanics` |
| **Opened** | 2024-06-12 |
| **Updated** | 2024-06-12 |

## Body

The definition of singularity functions of negative order,  $< x - a > ^n$ with $n < 0$, states that the function can be evaluated as 0 for all $x$, except when $x = a$, then it is evaluated as infinity. Singularity functions that are evaluated as infinity can cause problems in mechanics calculations.

Right now these singularity functions of negative order are removed from some calculations in the Beam module. 
An example of how this is done right now: 
```
#Removes the singularity functions of order < 0 from the bending moment equation used in this method
non_singular_bending_moment = sum(arg for arg in self.bending_moment().args if not arg.args[1].args[2] < 0)
```

This way of handling negative order singularity functions works, but it would be nice if there were special singularity functions for a use in mechanics that make this kind of removing the functions obsolete. 

These special mechanics singularity functions would work exacly the same as the normal singularity functions, except that they always return 0 when they are of negative order. In mechanics calculation the singular point of infinity has no meaning and should actually be evaluated as 0.

One of the ways this could be done is by adding a helper method `_mechanics_singularity_function` in the beam module. This would make the function available for calculations in this module. 

An even better way (in my opinion) would be to make the mechanics_singularity_function available to all users. This way users that do mechanics calculations 'by hand' instead of the beam module can also make use of the special singularity functions. 
