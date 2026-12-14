# 14858: sympy fails integrate rho**4*Abs(rho**2*sin(phi))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14858](https://github.com/sympy/sympy/issues/14858) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-07-02 |
| **Updated** | 2021-09-09 |

## Body

sympy fails to integrate the following:
```python
import sympy as sy
rho, phi, theta, r = sy.symbols('rho phi theta r')
eqn = rho**4*sy.Abs(rho**2*sy.sin(phi))
soln = sy.integrate(eqn,
                    (rho, 0, r),
                    (theta, 0, 2*sy.pi),
                    (phi, 0, sy.pi))
## correct answer 4*pi*r**7/7
```
Maple provides a correct solution.  This may be a more difficult integration than it appears on the surface.
