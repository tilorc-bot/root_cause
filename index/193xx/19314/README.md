# 19314: Bug in cumulative integral calculation with use of trigonometric functions (Euler spiral)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19314](https://github.com/sympy/sympy/issues/19314) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-05-14 |
| **Updated** | 2020-05-15 |

## Body

I wanted to calculate following statements with sympy 1.5.1 (windows):

![image](https://user-images.githubusercontent.com/12762439/81961648-f14aa480-9612-11ea-8ffb-d9b14190a053.png)

Those are the equations for [Euler spiral](https://en.wikipedia.org/wiki/Euler_spiral).

If I calculate the integral numerically with scipy, I get completely different results.

```python
s_01, s_02 = 0, 0
x_e = 1
a = 1
psi_0 = 0.7

# function argument
x = 1

###
# Sympy solution
from sympy import Symbol, integrate
import sympy as sp

x_sym = sp.Symbol("x")
E_sym = sp.Symbol("E")

expr_1_integral = sp.cos(-1*a/2*E_sym**2 + a*x_e*E_sym + psi_0)
s1_x = s_01 + integrate(expr_1_integral, (E_sym, 0, x_sym)).subs({x_sym: x}).evalf()

expr_2_integral = sp.sin(-1*a/2*E_sym**2 + a*x_e*E_sym + psi_0)
s2_x = s_02 + integrate(expr_2_integral, (E_sym, 0, x_sym)).subs({x_sym: x}).evalf()
print(s1_x, s2_x)
# -0.505990947741066 -0.849683190881992

###
# Scipy solution
import numpy as np
from scipy.integrate import trapz

x_array = np.arange(0, x, 1e-6)
int_x1_array = np.cos(-a/2*np.square(x_array) + a*x_e*x_array + psi_0)
s1_x = s_01 + trapz(int_x1_array, x_array)
int_x2_array = np.sin(-a/2*np.square(x_array) + a*x_e*x_array + psi_0)
s2_x = s_02 + trapz(int_x2_array, x_array)
print(s1_x, s2_x)
# 0.505990947741066 0.849683190881992
```

It is interesting, that if I set `psi_0 = 0` then I get exactly the same results (`0.934384163331167 0.323905232096089`) ...
