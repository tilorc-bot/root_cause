# 7721: integrate(sqrt((3*x+1)/x), x) can't do it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7721](https://github.com/sympy/sympy/issues/7721) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-07-09 |
| **Updated** | 2014-07-16 |

## Body

It returns the integral unevaluated:

```
In [1]: integrate(sqrt((3*x+1)/x), x)
Out[1]: 
⌠                 
⎮     _________   
⎮    ╱ 3⋅x + 1    
⎮   ╱  ───────  dx
⎮ ╲╱      x       
⌡                 
```

This was tested with the latest master (f5d21222df18cfd5e750337a086dc7feecb165e4).

