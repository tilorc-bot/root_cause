# 25746: Sympy stuck on an integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25746](https://github.com/sympy/sympy/issues/25746) |
| **State** | open |
| **Labels** | `Performance`, `integrals` |
| **Opened** | 2023-09-29 |
| **Updated** | 2023-09-30 |

## Body

Sympy (v. 1.12) gets stuck when calculating this integral

```
f = sp.sin(4*t)/(2 - sp.cos(2*t)**2)
sp.integrate(f, (t, sp.Rational(1, 2)*sp.pi, sp.pi))
``` 

However it gives the correct result, $0$, of this very similar integral in few seconds

 ```
f = sp.sin(2*t)/(2 - sp.cos(t)**2)
sp.integrate(f, (t, sp.pi, 2*sp.pi))
``` 
