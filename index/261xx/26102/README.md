# 26102: Confusing result for a Gaussian integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26102](https://github.com/sympy/sympy/issues/26102) |
| **State** | open |
| **Labels** | `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2024-01-21 |
| **Updated** | 2024-01-23 |

## Body

Hello,
```
var("x,z,z0", real=True) ; var("zR", positive=True)
int_x  = lambda u: simplify(integrate(u, (x,-oo, oo)))
I1 = int_x(abs(exp(-I/2 * x**2 / (I*zR + z)))**2)                   # Result is fine
I2 = int_x(abs(exp(-I/2 * x**2 / (I*zR + (z-z0))))**2)              # Result is confusing
```
Integral I2 the same thing as I1, but the result given by Sympy is very different and confusing.
Is there a way to obtain a simple result for I2?
