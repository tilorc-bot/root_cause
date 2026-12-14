# 24135: A linear system correctly solved symbolically is nots solved when partially specialized with complex constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24135](https://github.com/sympy/sympy/issues/24135) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `solvers.solve` |
| **Opened** | 2022-10-13 |
| **Updated** | 2022-10-20 |

## Body

Consider :

```python
from sympy import symbols, Eq, solve, I
L1, L2, L3, L4, C1, C2, C3, C4, M23, I1, I2, I3, I4, U, w, p, RL, J = \
symbols("L1, L2, L3, L4, C1, C2, C3, C4, M23, I1, I2, I3, I4, U, w, p, RL, J")
Sys = [Eq(I1*(J*L1*w - J/(C1*w)) + I2*J/(C1*w), U),
           Eq(I2*(J*L2*w - J/(C2*w) - J/(C1*w)) + I3*(J*M23*w + J/(C2*w)) + I1*J/(C1*w), 0),
           Eq(I2*(J*M23*w + J/(C2*w)) + I3*(J*L3*w - J/(C3*w) - J/(C2*w)) + I4*J/(C3*w), 0),
           Eq(I4*RL + I3*J/(C3*w) - I4*J/(C3*w), 0)]
IVars = [I1, I2, I3, I4]
Sol = solve(Sys, IVars)
Chk = [u.subs(Sol).simplify() for u in Sys]
```

This system is solved in a matter of milliseconds, and the (unique) solution is correct :

```python
>>> Chk
[True, True, True, True]
```

However, this :

```python
>>> Sys0 = [u.subs({J:I}) for u in Sys]
>>> Sol0 = solve(Sys0, IVars)
```
*“never” returns* (i. e. didn’t return after >90 minutes).


