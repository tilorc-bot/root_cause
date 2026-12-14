# 21360: Issues with simplifying Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21360](https://github.com/sympy/sympy/issues/21360) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2021-04-20 |
| **Updated** | 2022-05-28 |

## Body

The examples below show a few problems with `Piecewise` and `simplify`:

1. Simplify assumes that all conditions are Real and so `Ne(a, 0)` and `Ne(a, -2)` becomes `(a < -2) | ((-2 < a) & (a < 0)) | (0 < a)`. This does not work for complex values of `a`. I suspect that the problem is from using `as_set/as_relational` somewhere.
2. Simplify should be able to infer that if the first case is `Ne(a, 0) & Ne(a, -2)` then in subsequent cases we must have `Eq(a, 0) | Eq(a, -2)` so if the second condition is `Ne(a, 0)` then that implies `Eq(a, -2)` and we can substitute `-2` for `a` in the expression.
3. By the third case we know that `a = 0` since the condition for the second case was `Ne(a, 0)`. We must always have `Eq(a, 0)` in all cases after a case with the condition `Ne(a, 0)`. We can substitute `a=0` into the expression and conditions for all cases below the second case.
4. After 3 we know that the condition for the third case will always be `True` so the 4th case isn't needed.
5. In the output for `integrate(m.expand(), x).diff(x).simplify()` substituting `a = -2` into the expressions for the first and second cases gives the same expression so those cases can be combined. Likewise for `a=0` and the first and third cases.

With all of these taken together it should be possible for simplify to recover the original formula after integrating and differentiating without any Piecewise in the result. Note that all of these things should be done in `simplify` and *not* in `Piecewise.__new__`.

```python
In [10]: a = Symbol('a', real = True)

In [11]: m = (a*y + x**2)*(x**(a-1))

In [12]: integrate(m.expand(), x)
Out[12]: 
    ⎛⎧   a             ⎞   ⎛⎧ 2  a             ⎞
    ⎜⎪  x              ⎟   ⎜⎪x ⋅x              ⎟
    ⎜⎪  ──    for a ≠ 0⎟   ⎜⎪─────   for a ≠ -2⎟
a⋅y⋅⎜⎨  a              ⎟ + ⎜⎨a + 2             ⎟
    ⎜⎪                 ⎟   ⎜⎪                  ⎟
    ⎜⎪log(x)  otherwise⎟   ⎜⎪log(x)  otherwise ⎟
    ⎝⎩                 ⎠   ⎝⎩                  ⎠

In [13]: integrate(m.expand(), x).simplify()
Out[13]: 
⎧    a              a + 2                                          
⎪   x ⋅y⋅(a + 2) + x                                               
⎪   ─────────────────────     for (a > -2 ∧ a < 0) ∨ a > 0 ∨ a < -2
⎪           a + 2                                                  
⎪                                                                  
⎪        a                                                         
⎪       x ⋅y + log(x)                       for a ≠ 0              
⎨                                                                  
⎪                      a + 2                                       
⎪a⋅y⋅(a + 2)⋅log(x) + x                                            
⎪───────────────────────────               for a ≠ -2              
⎪           a + 2                                                  
⎪                                                                  
⎪     (a⋅y + 1)⋅log(x)                      otherwise              
⎩                                                                  

In [14]: integrate(m.expand(), x).diff(x)
Out[14]: 
    ⎛⎧ a           ⎞   ⎛⎧     a        a            ⎞
    ⎜⎪x            ⎟   ⎜⎪a⋅x⋅x    2⋅x⋅x             ⎟
    ⎜⎪──  for a ≠ 0⎟   ⎜⎪────── + ──────  for a ≠ -2⎟
    ⎜⎪x            ⎟   ⎜⎪a + 2    a + 2             ⎟
a⋅y⋅⎜⎨             ⎟ + ⎜⎨                           ⎟
    ⎜⎪1            ⎟   ⎜⎪       1                   ⎟
    ⎜⎪─   otherwise⎟   ⎜⎪       ─         otherwise ⎟
    ⎜⎪x            ⎟   ⎜⎪       x                   ⎟
    ⎝⎩             ⎠   ⎝⎩                           ⎠

In [15]: integrate(m.expand(), x).diff(x).simplify()
Out[15]: 
⎧ a - 1 ⎛       2⎞                                       
⎪x     ⋅⎝a⋅y + x ⎠  for (a > -2 ∧ a < 0) ∨ a > 0 ∨ a < -2
⎪                                                        
⎪      a                                                 
⎪   a⋅x ⋅y + 1                                           
⎪   ──────────                    for a ≠ 0              
⎪       x                                                
⎪                                                        
⎨         a + 2                                          
⎪  a⋅y + x                                               
⎪  ────────────                  for a ≠ -2              
⎪       x                                                
⎪                                                        
⎪     a⋅y + 1                                            
⎪     ───────                     otherwise              
⎪        x                                               
⎩   
```
