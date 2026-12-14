# 22895: How to solve the memory error while solving an equation with sympy?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22895](https://github.com/sympy/sympy/issues/22895) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-01-21 |
| **Updated** | 2022-01-21 |

## Body

**Description:**

Hello, I have tried to solve the Rayleigh-Lamb-Equation for the antisymmetric wave mode as shown in this paper (https://aip.scitation.org/doi/pdf/10.1063/1.3362397 ; page 3 of 9 top left). c_l and c_t are not the same as c in my example. c_l and c_t are the wavespeeds of the longitudinal wave and the transversal wave. My c is the phase velocity of the wavenumber k (k = 2*pi/lambda). Unfortunately I am not able to solve this equation because of a memory error. Can someone help me with this error message?

**My code:**

```
import numpy as np
from sympy import Eq, Symbol, solve, tan
c=Symbol("c")

E_Alu = [60e9,78e9]  # N/m^2
rho_Alu = float(2700)  # kg/m^3
Possionsz_Alu = 0.34

c_trans_Alu = np.sqrt(E_Alu[0]/(2*rho_Alu*(1+Possionsz_Alu)))  # m/s
c_longi_Alu = np.sqrt((E_Alu[0]*(1-Possionsz_Alu))/(rho_Alu*(1-Possionsz_Alu-2*Possionsz_Alu**2)))  # m/s

f = 135e3  # Hz

omega = 2*np.pi*f

h = 0.5  # mm

k = 2*np.pi*f/c

q = ((omega/c_trans_Alu)**2-k**2)**0.5
p = ((omega/c_longi_Alu)**2-k**2)**0.5

Eqn = Eq((tan(q*h))/(tan(p*h)),-(q**2-k**2)**2/(4*k**2*p*q))

result = solve(Eqn,c)
print(result)
```

**Error message:**

```
result = solve(Eqn,c)
Traceback (most recent call last):

..Temp/ipykernel_15740/1824493134.py", line 1, in <module>
    result = solve(Eqn,c)

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 1095, in solve
    solution = _solve(f[0], *symbols, **flags)

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 1686, in _solve
    rv = set(_solve(eq, symbol, **flags))

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 1383, in _solve
    soln = _solve(m, symbol, **flags)

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 1701, in _solve
    soln = _tsolve(f_num, symbol, **flags)

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 2679, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)

...\anaconda3\lib\site-packages\sympy\solvers\solvers.py", line 1475, in _solve
    poly = Poly(f_num)

...\anaconda3\lib\site-packages\sympy\polys\polytools.py", line 164, in __new__
    return cls._from_expr(rep, opt)

...\anaconda3\lib\site-packages\sympy\polys\polytools.py", line 294, in _from_expr
    return cls._from_dict(rep, opt)

...\anaconda3\lib\site-packages\sympy\polys\polytools.py", line 243, in _from_dict
    return cls.new(DMP.from_dict(rep, level, domain), *gens)

...\anaconda3\lib\site-packages\sympy\polys\polyclasses.py", line 274, in from_dict
    return cls(dmp_from_dict(rep, lev, dom), dom, lev)

...\anaconda3\lib\site-packages\sympy\polys\densebasic.py", line 1012, in dmp_from_dict
    h.append(dmp_from_dict(coeff, v, K))

...\anaconda3\lib\site-packages\sympy\polys\densebasic.py", line 1012, in dmp_from_dict
    h.append(dmp_from_dict(coeff, v, K))

...\anaconda3\lib\site-packages\sympy\polys\densebasic.py", line 1012, in dmp_from_dict
    h.append(dmp_from_dict(coeff, v, K))

...\anaconda3\lib\site-packages\sympy\polys\densebasic.py", line 1012, in dmp_from_dict
    h.append(dmp_from_dict(coeff, v, K))

...\anaconda3\lib\site-packages\sympy\polys\densebasic.py", line 1014, in dmp_from_dict
    h.append(dmp_zero(v))
```
