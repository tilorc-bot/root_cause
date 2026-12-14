# 20693: Integrating with respect to function gives wrong results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20693](https://github.com/sympy/sympy/issues/20693) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-12-29 |
| **Updated** | 2021-01-16 |

## Body

Integrating with respect to function gives wrong results when power is negative.
``` python
In [1]: f=Function('f')

In [2]: x=symbols('x')

In [3]: Integral(f(x)**2, f(x)).doit()
Out[3]: 
 3
f (x)
─────
  3

In [4]: Integral(1/f(x), f(x))
Out[4]: 
⌠
⎮  1
⎮ ──── d(f(x))
⎮ f(x)
⌡

In [5]: Integral(1/f(x), f(x)).doit()
Out[5]: 1

In [6]: Integral(1/f(x)**3, f(x)).doit()
Out[6]: 
  1
─────
 2
f (x)
