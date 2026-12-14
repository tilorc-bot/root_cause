# 17602: Wrong results for Beam when length and base_char are represented by the same symbol.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17602](https://github.com/sympy/sympy/issues/17602) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2019-09-10 |
| **Updated** | 2019-11-21 |

## Body

The `base_char` which represents any point on the beam is by default set as symbol `x`. But the problem arises when we enter the beam length also as symbol `x` and donot explicitly set the `base_char` to some other variable.
```
>>> x = symbols('x')
>>> b = Beam(x, 20, 30)     # x represents both length & variable
>>> b.apply_load(20, 0, 0, end=x/2)
>>> b.bc_deflection = [(0, 0)]
>>> b.bc_slope = [(0, 0)]
>>> b.deflection() 
          4
        x  
   4   <─> 
<x>     2  
──── - ────
720    720 
```

Correct result when different symbols are used.
```
>>> l = symbols('l')
>>> b = Beam(l, 20, 30)       
>>> b.apply_load(20, 0, 0, end=l/2)
>>> b.bc_deflection = [(0, 0)]
>>> b.bc_slope = [(0, 0)]
>>> b.deflection()              # correct value
       3        4                   4
   -l       -l                l      
x⋅<───>    <───>       4   <- ─ + x> 
    2        2      <x>       2      
──────── + ────── + ──── - ──────────
  180       720     720       720    
```
@jashan498 @moorepants 

