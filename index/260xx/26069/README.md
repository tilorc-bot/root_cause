# 26069: Simpler results are possible from reduce_inequalities when the variable is an integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26069](https://github.com/sympy/sympy/issues/26069) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-13 |
| **Updated** | 2024-01-13 |

## Body

Something like

```
>>> x = symbols('x', integer=True)
>>> reduce_inequalities(4*x**3 - 4*x**2 + x - 2147483647 > 0)
CRootOf(4*x**3 - 4*x**2 + x - 2147483647, 0) < x
```

could be simplified to 

```
>>> x > int(CRootOf(4*x**3 - 4*x**2 + x - 2147483647, 0))
x > 813
```

and in general, when the variable is an integer, simplifications like this that replace complex numeric expressions with the floor or ceiling can be done. 

I don't know if it makes more sense to do this in reduce_inequalities or to have a separate function that does this simplification (e.g., it could be done in `refine`). 
