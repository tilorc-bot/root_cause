# 17132: Non-deterministic exception from integrals/poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17132](https://github.com/sympy/sympy/issues/17132) |
| **State** | open |
| **Labels** | `integrals`, `polys` |
| **Opened** | 2019-06-30 |
| **Updated** | 2026-11-30 |

## Body

The script below fails non-deterministically for me:
```python
from sympy import *

t = Symbol('t')
f = t*exp(-3*t**2/2) + exp(t**2/2)
print(integrate(f, t))
```
Half the time I get
```console
$ python z.py 
sqrt(2)*sqrt(pi)*erfi(sqrt(2)*t/2)/2 - exp(-3*t**2/2)/3
```
which I think is the right answer.

The other half of the time I get:
```console
$ python z.py 
Traceback (most recent call last):
  File "z.py", line 5, in <module>
    print(integrate(f, t))
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/integrals.py", line 1520, in integrate
    return integral.doit(**doit_flags)
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/integrals.py", line 573, in doit
    antideriv = self._eval_integral(
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/integrals.py", line 905, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 1754, in risch_integrate
    ans, i, b = integrate_hyperexponential(fa, fd, DE, conds=conds)
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 1521, in integrate_hyperexponential
    i = p - (qd*derivation(qa, DE) - qa*derivation(qd, DE)).as_expr()/\
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 898, in derivation
    r += (d*pv.diff(v)).as_poly(t)
TypeError: unsupported operand type(s) for +=: 'Poly' and 'NoneType'
```
This happens with both Python 3.5 and 3.8 on OSX.
