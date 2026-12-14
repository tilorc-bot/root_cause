# 23613: Incorrect Result from Integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23613](https://github.com/sympy/sympy/issues/23613) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2022-06-10 |
| **Updated** | 2022-06-19 |

## Body

Consider the following example:
```py
import sympy, platform
from sympy import *

print(f"Sympy {sympy.__version__}, Python {'.'.join(platform.python_version_tuple())}\n")

init_printing(use_unicode=True)

C = Symbol("C")
x = Symbol("x")

fx = (C+cos(x)) ** (-1)
I = Integral( fx, ( x, 0,2*pi ) )
pprint(I)
print()

pprint(simplify(I.doit()))
```
This prints:
```text
Sympy 1.10.1, Python 3.10.4

2⋅π              
 ⌠               
 ⎮      1        
 ⎮  ────────── dx
 ⎮  C + cos(x)   
 ⌡               
 0               

⎧-∞  for C = -1
⎨              
⎩0   otherwise 
```
It seems that this result is incorrect.

(Note: to convince yourself of that, consider for example C=1000. In this case, the integrand will be between 1/999 and 1/1001, and we might expect an integral roughly 2π/1000. In any case, such an integrand would always be positive, so the result should be positive. However, sympy says the result will be zero.)
