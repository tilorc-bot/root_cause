# 19188: Another integral that is evaluated by Wolfram but not by Sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19188](https://github.com/sympy/sympy/issues/19188) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-04-24 |
| **Updated** | 2020-04-25 |

## Body

I tried to compute an integral with the script below.

```
from sympy import *

r, s, d = symbols('r s d')

f = -r*atan(r/sqrt(d**2 + s**2))/(2*(d**2 + s**2)**Rational(3,2))

I=integrate(f,s)
```

But the integral that appears in variable `I` is unevaluated. It it easy to check that Wolfram is able to compute this integral. It would be nice to see a new version of Sympy being able to do it too
