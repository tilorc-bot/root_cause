# 21066: Integration fails with "Invalid NaN comparison"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21066](https://github.com/sympy/sympy/issues/21066) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2021-03-10 |
| **Updated** | 2021-03-20 |

## Body

Running the following code

```
#!/usr/bin/env python3
import sympy
from sympy import Eq, exp, integrate, oo, pi, simplify, sin, cos, solve, sqrt

# define symbols
a,mu,sigma,sigma2,phi,vperp = sympy.symbols("a mu sigma sigma2 phi vperp", positive=True)
vpara = sympy.symbols("vpara", real=True)

# drifting bi-Maxwellian with unknown normalization
h = a * exp(- (vperp*sin(phi))**2 / (2 * sigma**2)) * exp(- (vperp*cos(phi))**2 / (2 * sigma**2)) * exp(- (vpara-mu)**2 / (2 * sigma2**2))
# the vperp comes from the volume element in phi-vpara-vperp space
I1 = integrate(integrate(integrate( h*vperp , (phi,0,2*pi) ), (vperp,0,oo) ), (vpara,-oo,oo))
# compute normalization
asol = solve(Eq(I1, 1), a)[0]
# correctly normalized bi-Maxwellian with drift
f = simplify(h.subs(a, asol))
# compute moment of distribution function related to the thermal force
I2 = integrate(integrate(integrate(vpara/sqrt(vpara**2+vperp**2) * 1/(vpara**2+vperp**2) *  f*vperp , (phi,0,2*pi) ), (vperp,0,oo) ), (vpara,-oo,oo))
# we don't even get here
print(I2)
```

results in the following error message after a few minutes

```
Traceback (most recent call last):
  File "./minimal3.py", line 18, in <module>
    I2 = integrate(integrate(integrate(vpara/sqrt(vpara**2+vperp**2) * 1/(vpara**2+vperp**2) *  f*vperp , (phi,0,2*pi) ), (vperp,0,oo) ), (vpara,-oo,oo))
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/integrals.py", line 1544, in integrate
    return integral.doit(**doit_flags)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/integrals.py", line 594, in doit
    function, xab[0], **eval_kwargs)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/integrals.py", line 1079, in _eval_integral
    result = manualintegrate(g, x)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py", line 1654, in manualintegrate
    result = _manualintegrate(integral_steps(f, var))
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py", line 1329, in integral_steps
    fallback_rule)(integral)
  File "~/.local/lib/python3.7/site-packages/sympy/strategies/core.py", line 85, in do_one_rl
    result = rl(expr)
  File "~/.local/lib/python3.7/site-packages/sympy/strategies/core.py", line 85, in do_one_rl
    result = rl(expr)
  File "~/.local/lib/python3.7/site-packages/sympy/strategies/core.py", line 65, in null_safe_rl
    result = rule(expr)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py", line 321, in _alternatives
    result = rule(integral)
  File "~/.local/lib/python3.7/site-packages/sympy/strategies/core.py", line 33, in conditioned_rl
    return rule(expr)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py", line 611, in parts_rule
    result = _parts_rule(integrand, symbol)
  File "~/.local/lib/python3.7/site-packages/sympy/integrals/manualintegrate.py", line 595, in _parts_rule
    if r and r[0].subs(dummy, 1).equals(dv):
  File "~/.local/lib/python3.7/site-packages/sympy/core/expr.py", line 743, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)
  File "~/.local/lib/python3.7/site-packages/sympy/core/expr.py", line 651, in is_constant
    simultaneous=True)
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 944, in subs
    return rv.xreplace(reps)
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 1138, in xreplace
    value, _ = self._xreplace(rule)
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 1153, in _xreplace
    a_xr = _xreplace(rule)
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 1153, in _xreplace
    a_xr = _xreplace(rule)
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 1153, in _xreplace
    a_xr = _xreplace(rule)
  [Previous line repeated 3 more times]
  File "~/.local/lib/python3.7/site-packages/sympy/core/basic.py", line 1160, in _xreplace
    return self.func(*args), True
  File "~/.local/lib/python3.7/site-packages/sympy/core/relational.py", line 702, in __new__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```
