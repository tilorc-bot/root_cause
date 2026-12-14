# 13645: sympy hangs on evaluating expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13645](https://github.com/sympy/sympy/issues/13645) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-11-28 |
| **Updated** | 2020-04-06 |

## Body

From at least sympy 0.7.6 through the latest checkout (Nov 27, 2017 1.1.2-dev), the below minimal-ish example causes sympy to hang indefinitely.

```
from sympy import sqrt, symbols, sin, cos, log, exp

r,r_m  = symbols('r r_m', positive=True)
th = symbols('th', real=True)
a,M = symbols('a M', real=True)
kappa,gamma = symbols('kappa gamma', real=True)

l  = sqrt(M/r_m**3) * (r_m**4 + r_m**2*a**2 - 2*M*r_m*a**2 - a*sqrt(M*r_m)*(r_m**2-a**2))
l /= r_m**2 - 3*M*r_m + 2*a*sqrt(M*r_m)

Delta = r**2 - 2*M*r + a**2
Sigma = r**2 + a**2*cos(th)**2
A = (r**2 + a**2)**2 - Delta*a**2*sin(th)**2

tmp3 = sqrt(1 + l**2*Sigma**2*Delta/(sin(th))**2)
ln_h  = log( (1 + tmp3) / (Sigma*Delta/A) ) - tmp3
hm1 = exp(ln_h) - 1

print("sympy will hang here, computing rho0:")
rho0 = ( hm1*(gamma-1)/(kappa*gamma) )**(1/(gamma - 1))
```
