# 26798: `nonlinsolve` raises `AttributeError: 'Complexes' object has no attribute 'as_base_exp'`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26798](https://github.com/sympy/sympy/issues/26798) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2024-07-11 |
| **Updated** | 2024-07-11 |

## Body

I'm trying to solve the following system with `nonlinsolve`:

```
u00, u01, u10, u11 = symbols("u:2(:2)")
v00, v01, v10, v11 = symbols("v:2(:2)")
a00, a01, a10, a11 = symbols("a:2(:2)")
system = [-a00 + u00*v00 + u01*v10, -a01 + u00*v11 + u01*v01, -a10 + u10*v10 + u11*v00, -a11 + u10*v01 + u11*v11]
variables = [u00, u01, u10, u11, v00, v01, v10, v11]
nonlinsolve(system, variables)
```

However this raises `AttributeError: 'Complexes' object has no attribute 'as_base_exp'` at line 432 of `sympy/core/mul.py`: `b1, e1 = o1.as_base_exp()`

`solve` can solve this system of equations just fine, so I don't think it's an issue with the equations themselves.

I'm using sympy 1.13.0 and python 3.11
