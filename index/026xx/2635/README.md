# 2635: Too slow series expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2635](https://github.com/sympy/sympy/issues/2635) |
| **State** | open |
| **Labels** | `Performance`, `series` |
| **Opened** | 2013-11-28 |
| **Updated** | 2026-12-02 |

## Body

This simple script:

``` python
from sympy import var, erf, pi
from timeit import default_timer as clock

def rpoisson(e, x):
    return (-(e.diff(x, 2) + 2/x*e.diff(x))/(4*pi)).simplify()

var("r alpha beta gamma delta")

e = erf(alpha*r+beta*r**3+gamma*r**5+delta*r**6)/r
n = rpoisson(e, r)
t1 = clock()
s = n.diff(r).series(r, 0, 5)
t2 = clock()
print "Result:", s
print "Total time:", t2-t1
```

Takes 2 minutes to run:

```
Result: r*(-2*alpha**5/pi**(3/2) + 20*alpha**2*beta/pi**(3/2) - 20*gamma/pi**(3/2)) + r**3*(2*alpha**7/pi**(3/2) - 42*alpha**4*beta/pi**(3/2) + 84*alpha**2*gamma/pi**(3/2) + 84*alpha*beta**2/pi**(3/2)) - 45*delta*r**2/pi**(3/2) + 140*alpha**2*delta*r**4/pi**(3/2) + O(r**5)
Total time: 116.955345869
```

All time is actually spent in the `series()` call, not in `diff()`.

This shouldn't really be that complicated to do. I am posting it here as an example of something where SymPy is slow for a real life example.

(The application here is that I am trying to figure out an analytic expression for a pseudopotential, that I can fit some output of a numerical program, that doesn't give very high quality smooth result. I am checking how the series expansion of the charge density looks like, computed using `rpoisson`.)

