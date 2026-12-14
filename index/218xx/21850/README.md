# 21850: SOPform shows different results in SymPY live shell vs python terminal

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21850](https://github.com/sympy/sympy/issues/21850) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2021-08-10 |
| **Updated** | 2021-08-11 |

## Body

When running these commands into a python terminal the following result is displayed:
```
>>> y1,y0,n1,n2,n3 = symbols('y1 y0 n1 n2 n3')
>>> minterms = [[('x',),('x',),('x',),('x',),0]]
>>> dontcares = []
>>> SOPform([y1,y0,n1,n2,n3],minterms,dontcares)
~n1 & ~n2 & ~n3 & ~y0 & ~y1
```
However on the sympy live shell only ~n3 is displayed which is correct. The python terminal used to match with the live shell, anyone know what changed recently?

