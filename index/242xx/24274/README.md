# 24274: Integrating meijerg / heaviside gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24274](https://github.com/sympy/sympy/issues/24274) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2022-11-18 |
| **Updated** | 2026-09-05 |

## Body

Hei,
consider the following problem:

```
import sympy as sp
x = sp.Symbol('x')
mu = sp.Symbol('mu')
f = sp.Heaviside(x-mu)
print(sp.integrate(sp.integrate(f, (x, 0, 1)), (mu, 0, 1)).evalf())
print(sp.integrate(sp.integrate(f*f, (x, 0, 1)), (mu, 0, 1)).evalf())
```
Running this code with sympy 1.8 results in 
```
0.500000000000000
1.00000000000000
```
which is wrong, both should be `0.5`.
