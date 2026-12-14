# 26381: inverse_laplace_transform result depends on formatting of S-domain function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26381](https://github.com/sympy/sympy/issues/26381) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-21 |
| **Updated** | 2024-03-21 |

## Body

This appears to be related to Issue# 26329 regarding simplification of exponentials.

`from sympy import *

# Temp solution for simplifying exponentials from Issue# 26329: 
def nexpand(eq, exact=True, **hints):
    n, d = fraction(eq, exact=exact)
    return n.expand(**hints)/d

# Define the symbolic variables:
ka, C0 = symbols('ka C0', positive=True)
t, s = symbols('t s')

# S-domain (produced by sympy in process of solving ODE) is not successfully inverted:
Cs = (C0*exp(s) + 1)*exp(-s)/(ka + s)
Ct = inverse_laplace_transform(Cs,s,t)

# Success if numerator is expanded before inverse LT:
Cs2 = nexpand(Cs)
Ct2 = inverse_laplace_transform(Cs2,s,t)

# Outputs
print("Cs:", Cs)
print("Ct:", Ct)
print("Cs2:", Cs2)
print("Ct2:", Ct2)`

Cs: (C0*exp(s) + 1)*exp(-s)/(ka + s)
Ct: C0*InverseLaplaceTransform(1/(ka + s), s, t, _None) + exp(-ka*t + ka)*Heaviside(t - 1)
Cs2: (C0 + exp(-s))/(ka + s)
Ct2: (C0*Heaviside(t) + exp(ka)*Heaviside(t - 1))*exp(-ka*t)

