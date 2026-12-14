# 27185: Double integral of sqrt(4 - r**2) * r fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27185](https://github.com/sympy/sympy/issues/27185) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2024-10-23 |
| **Updated** | 2024-11-17 |

## Body

In https://live.sympy.org/ (with Sympy 1.11.1)
The code
```python
from sympy import *
r, theta = symbols('r theta')
2 * integrate(integrate(sqrt(4 - r**2) * r, (r, 0, 2*cos(theta))), (theta, 0, pi/2))
```
only prints
![Image](https://github.com/user-attachments/assets/aa00565a-8bd8-47d5-b08f-fcf523fb6e08)
.
In comparison, Mathematica 14 gives:
![Image](https://github.com/user-attachments/assets/fb4261c1-2e88-47e7-9903-5a83835fbee2)

