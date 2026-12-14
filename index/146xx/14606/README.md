# 14606: infinite integral of exp(-rx) when r is real could be simpler

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14606](https://github.com/sympy/sympy/issues/14606) |
| **State** | open |
| **Labels** | `Enhancement`, `integrals` |
| **Opened** | 2018-04-05 |
| **Updated** | 2018-04-05 |

## Body

This gives the correct result:
```
>>> p = Symbol('p', positive=True)
>>> integrate(exp(-p*x), (x, 0, oo))
1
─
p
```
But if the constant is merely real, we get an correct but not-as-simple-as-it-could-be result:
```
>>> r = Symbol('r', real=True)
integrate(exp(-r*x), (x, 0, oo))
⎧    1           π           
⎪    ─       for ─ > │arg(r)│
⎪    r           2           
⎪                            
⎪∞                           
⎨⌠                           
⎪⎮  -r⋅x                     
⎪⎮ ℯ     dx     otherwise    
⎪⌡                           
⎪0                           
⎩                            
```
Note `Abs(arg(r))` can be either 0 or pi so this can simplify to:
```
>>> Piecewise((1/r, r > 0), (S.Infinity, True))
⎧1           
⎪─  for r > 0
⎨r           
⎪            
⎩∞  otherwise
```
