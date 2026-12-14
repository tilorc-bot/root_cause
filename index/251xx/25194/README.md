# 25194: Exponential integrals and bessel functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25194](https://github.com/sympy/sympy/issues/25194) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-31 |
| **Updated** | 2023-05-31 |

## Body

sympy doesn't seem to know how to integrate certain integrals that contain exponentials of trigonometric functions that evaluate to (modified) Bessel functions.

The easiest example is this:
```python
import sympy as sp
from sympy import exp,cos,integrate,besseli,pi,Eq,symbols

z,theta = symbols("z theta", positive=True)
I = 1/pi * integrate(exp(z*cos(theta)), (theta,0,pi))
B = besseli(0,z)

print(I.simplify())       # expect besseli(0,z)
print((I-B).simplify())   # expect 0
print(Eq(I,B).simplify()) # expect true
```
For more such integrals see [https://dlmf.nist.gov/10.32](https://dlmf.nist.gov/10.32)
