# 26744: Incorrect result for definite integral related to gaussian integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26744](https://github.com/sympy/sympy/issues/26744) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2024-06-26 |
| **Updated** | 2024-06-26 |

## Body

Code:
```py
import sympy as sp

# Define the variables
x = sp.symbols('x')
a = sp.symbols('a', real=True, positive=True)
omega = sp.symbols('omega', real=True)
iota = sp.I

# Define the function
f = sp.exp(-a * x**2 - iota * omega * x)

# Compute the integral
integral = sp.integrate(f, (x, -sp.oo, sp.oo))

sp.simplify(integral)
```
Output

$\frac{\sqrt{\pi} e^{- \frac{\omega^{2}}{4 a}}}{\sqrt{a}}$



Expected Output


$\frac{ e^{- \frac{\omega^{2}}{4 a}}}{\sqrt{ 2 a}}$


Python Version: 3.10.12
Environment: Google Colab
