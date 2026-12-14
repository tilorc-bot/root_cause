# 7836: Integration error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7836](https://github.com/sympy/sympy/issues/7836) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-08-07 |
| **Updated** | 2019-04-07 |

## Body

Hi,

I am trying to integrate the sum of two fractions.
- If I integrate their sum, I get the wrong result.
- If I split the two terms, refactor them, integrate separately and then sum, the result is correct.

Code to reproduce the issue:

``` python
import sympy
print sympy.__version__
from sympy.abc import x
TF = 2/(x - 1) + 1/(x - 1)**2
print "Function TF:", TF

# first result
w = sympy.Symbol('w')
fw = TF.subs({x:sympy.exp(sympy.I*w)})*sympy.exp(sympy.I*w)
print 'Integrand:', fw
r = sympy.integrate(fw, (w, -sympy.pi, sympy.pi))
print 'Result:', r

print "Integrate the two terms separately:"
# split TF apart and
# refactor in terms of x**-1
TF1 = 2*x**-1/(1-x**-1)
TF2 = x**-2/(1 - x**-1)**2
# check for correctness
print "TF1 + TF2 - TF =", sympy.cancel(TF1 + TF2 -  TF)
print sympy.apart(sympy.together(TF1+TF2)) == TF

print "Function TF1:", TF1
fw = TF1.subs({x:sympy.exp(sympy.I*w)})*sympy.exp(sympy.I*w)
print 'Integrand:', fw
r1 = sympy.integrate(fw, (w, -sympy.pi, sympy.pi))
print 'Result:', r1

print "Function TF2:", TF2
fw = TF2.subs({x:sympy.exp(sympy.I*w)})*sympy.exp(sympy.I*w)
print 'Integrand:', fw
r2 = sympy.integrate(fw, (w, -sympy.pi, sympy.pi))
print 'Result:', r2

print "r1+r2 == r :", (r1+r2 == r)
# in fact, r is wrong and r1 and r2 are correct
assert (r1+r2 == r)
```

On my machine (Python 2.7.6) I get:

```
0.7.5
Function TF: 2/(x - 1) + (x - 1)**(-2)
Integrand: (2/(exp(I*w) - 1) + (exp(I*w) - 1)**(-2))*exp(I*w)
Result: 0
Integrate the two terms separately:
TF1 + TF2 - TF = 0
True
Function TF1: 2/(x*(1 - 1/x))
Integrand: 2/(1 - exp(-I*w))
Result: 4*pi
Function TF2: 1/(x**2*(1 - 1/x)**2)
Integrand: exp(-I*w)/(1 - exp(-I*w))**2
Result: 0
r1+r2 == r : False
Traceback (most recent call last):
  File "sympybug.py", line 37, in <module>
    assert (r1+r2 == r)
AssertionError
```

Thanks for all the good work!

G

