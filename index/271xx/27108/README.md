# 27108: Wrong integration involving Dirac Delta

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27108](https://github.com/sympy/sympy/issues/27108) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2024-09-24 |
| **Updated** | 2024-09-24 |

## Body

```x = symbols("x", real=True)
inf_bounds = (-sp.oo, sp.oo)
f = exp(-abs(x))
integrate(f * f, (x, *inf_bounds))
```
gives the correct result, 1.
Then, subtracting a Dirac Delta from the first f:
```
g = 2 * sp.functions.special.delta_functions.DiracDelta(x)
integrate((f - g) * f, (x, *inf_bounds))
```
gives 1 again. So the Dirac Delta is dropped, it doesn't change the result. The correct result is -1.
Curiously, if we evaluate a simple product of f * g:
```
integrate(g * f, (x, *inf_bounds))
```
it correctly returns 2. So only if the Dirac Delta is in a subexpression, it gets ignored. If we expand the parentheses, the calculation is still wrong (1).
