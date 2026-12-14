# 11436: Fifth order equation with complex coefficients not solved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11436](https://github.com/sympy/sympy/issues/11436) |
| **State** | open |
| **Labels** | `polys`, `solvers.solve` |
| **Opened** | 2016-07-26 |
| **Updated** | 2025-03-06 |

## Body

Apologies if this is really just a feature request to handle a case not covered in #1746, but here is an example of a fifth order equation with complex coefficients that cannot be handled in 1.0:

``` python
In [2]: solve(1 + x + 1/2 * x**2 + 1/6 * x**3 + 1/24 * x**4 + 1/120 * x**5 - I)
Out[2]: []
```

In contrast, Mathematica solves it quite happily:

``` mathematica
Solve[1 + x + 1/2 x^2 + 1/6 x^3 + 1/24 x^4 + 1/120 x^5 - I == 0] // N

{{x -> -3.05392 + 0.849706 I}, {x -> -2.1855 - 
    2.33007 I}, {x -> -0.262118 + 3.16381 I}, {x -> -0.00516977 + 
    1.59245 I}, {x -> 0.506707 - 3.2759 I}}
```

Ref: jverzani/SymPy.jl#79 @YingboMa

