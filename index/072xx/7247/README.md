# 7247: Implement Constant Simplification with multiple variables.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7247](https://github.com/sympy/sympy/issues/7247) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.constantsimp`, `solvers.dsolve.system` |
| **Opened** | 2014-03-09 |
| **Updated** | 2021-06-29 |

## Body

Currently ODE module has a constant simplifier but it works only in the case there is only one independent variable. Implementing the constant simplifier for multiple will help enhancing the PDE module. For now it raises a `NotImplementError` see ln 786-787 of `sympy.solvers.pde` function `pde_1st_linear_variable_coeff`

``` python
        raise NotImplementedError("Cannot solve the partial differential equation due"
            " to inability of constantsimp")
```

There is a paper by Neil Soiffer called "Collapsing Constants" that deals with this problem.

http://www.cs.berkeley.edu/~fateman/papers/CollapsingConstants-Soiffer.pdf

`Suggested Labels: Enhancement, PDE`

