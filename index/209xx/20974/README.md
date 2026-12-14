# 20974: Equations with conjugate symbols does not solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20974](https://github.com/sympy/sympy/issues/20974) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2021-02-18 |
| **Updated** | 2021-02-18 |

## Body

I have stumbled upon solving some exercises for equations with conjugate operations that sympy isn't able to solve.
The linear or polynomial equations with conjugate symbols need simple augmentation procedure (expanding x -> a + b*I where a, b are assumed to be real) and I neither find that these equations are solvable in any interface of sympy.

```python3
from sympy import *

z1, z2 = symbols('z_1 z_2')
eqn1 = Eq(z1 + z2, S(7)/2 - 6*I) 
eqn2 = Eq(2*conjugate(z1) + 3*I*z2, 22 + 7*I)

solve([eqn1, eqn2], [z1, z2])
```
```python3
solveset(z1**2 + conjugate(z1), z1)
```
