# 8623: Error in symbolic integration: integrate((1+cos(2*x))/(3-cos(2*x)),(x,0,pi)) returns -pi

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8623](https://github.com/sympy/sympy/issues/8623) |
| **State** | open |
| **Labels** | `Performance`, `integrals.definite` |
| **Opened** | 2014-12-17 |
| **Updated** | 2019-11-19 |

## Body

When integrating with sympy something goes wrong - maybe a bug:

```
x = Symbol('x')
s = (cos(x)**2 / (1 + sin(x)**2))
integrate(s, (x, 0, pi))
```

the answer from sympy is -pi
Correct value is pi*(sqrt(2)-1)

Help needed!

--Staffan

