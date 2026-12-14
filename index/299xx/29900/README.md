# 29900: integrate(f(x**n), x) returns a sign-wrong antiderivative when the integration variable is assumed negative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29900](https://github.com/sympy/sympy/issues/29900) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2026-06-17 |
| **Updated** | 2026-06-17 |

## Body

There is an integration bug. Below is the code to reproduce it. When the integration variable is declared with negative=True, integrate returns an incorrect indefinite antiderivative for some integrands.

Reproducible example:
```python
from sympy import Symbol, integrate, diff, sin

x = Symbol("x", negative=True)
F = integrate(sin(x**3), x)  # antiderivative sympy returns

# d/dx of the antiderivative must equal the integrand.
for xv in [-0.5, -1.0, -1.7, -2.0]:
    lhs = diff(F, x).subs(x, xv).evalf()  # what sympy's antiderivative gives
    rhs = sin(xv**3).evalf()  # the actual integrand
    print(f"x={xv}:  diff(F)={lhs: .6f}   sin(x^3)={rhs: .6f}")

"""
OUTPUTS:
x=-0.5:  diff(F)= 0.124675   sin(x^3)=-0.124675
x=-1.0:  diff(F)= 0.841471   sin(x^3)=-0.841471
x=-1.7:  diff(F)=-0.979945   sin(x^3)= 0.979945
x=-2.0:  diff(F)= 0.989358   sin(x^3)=-0.989358
"""
```
--
Version:
- SymPy 1.14.0
- Python 3.14.4
- Linux
