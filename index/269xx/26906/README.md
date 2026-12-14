# 26906: Real Spherical Harmonics

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26906](https://github.com/sympy/sympy/issues/26906) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-03 |
| **Updated** | 2024-08-03 |

## Body

Hi @certik,

Thank you for maintaining the sympy.

Here is the code where simplify(Znm(3, -1, theta, phi).expand(func=True)) failed to cancel out the imaginary part symbolically.

 
```
from sympy import symbols, I, sin, cos, simplify, exp
from sympy.functions.special.spherical_harmonics import Znm
# Define symbolic variables
theta, phi = symbols('theta phi')
display(simplify(Znm(3, -1, theta, phi).expand(func=True)) )
```

Best,
J

