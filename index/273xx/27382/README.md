# 27382: Wrong solution for finding roots of complex function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27382](https://github.com/sympy/sympy/issues/27382) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-12-19 |
| **Updated** | 2025-01-11 |

## Body

```
a,b,c,d,e, =sp.symbols('a,b,c,d,e',Complex=True)
fun =  -2*a*d*conjugate(d) + 2*a*e*conjugate(e) + 2*b*c*conjugate(d) - 2*b*e*conjugate(c) - 2*c*conjugate(b)*conjugate(e) + 2*d*conjugate(b)*conjugate(c)
solve(fun,d)
```
This returns 
[e, -e + 2*b*c/a]
but both of those solutions are wrong.
