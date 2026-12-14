# 24139: NotImplementedError: Result depends on the sign of sign(log(sqrt(2)*cos(x)))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24139](https://github.com/sympy/sympy/issues/24139) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2022-10-15 |
| **Updated** | 2022-10-18 |

## Body

I was testing SymPy to see if I could find an integral that it couldn't handle (but purportedly has a solution). Here is an AMM Problem:

 [Problem 12362 - 10 - A. Garcia (France).](https://www.mat.uniroma2.it/~tauraso/AMM/amm.html)

![](https://www.mat.uniroma2.it/~tauraso/AMM/Gif/12362.gif)

```python
from sympy import *
n = Symbol('n', integer=True, positive=True)
x = Symbol('x', real=True)

f = n / ((sqrt(2) * cos(x))**n + (sqrt(2) * sin(x))**n)
limit(integrate(f, (x, 0, pi / 2)), n, oo)
```

```python
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3/dist-packages/sympy/series/limits.py", line 62, in limit
    return Limit(e, z, z0, dir).doit(deep=False)
  File "/usr/lib/python3/dist-packages/sympy/series/limits.py", line 344, in doit
    r = gruntz(e, z, z0, dir)
  File "/usr/lib/python3/dist-packages/sympy/series/gruntz.py", line 699, in gruntz
    r = limitinf(e0, z)
  File "/usr/lib/python3/dist-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/usr/lib/python3/dist-packages/sympy/series/gruntz.py", line 450, in limitinf
    c0, e0 = mrv_leadterm(e, x)
  File "/usr/lib/python3/dist-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/usr/lib/python3/dist-packages/sympy/series/gruntz.py", line 537, in mrv_leadterm
    f, logw = rewrite(exps, Omega, x, w)
  File "/usr/lib/python3/dist-packages/sympy/series/gruntz.py", line 620, in rewrite
    raise NotImplementedError('Result depends on the sign of %s' % sig)
NotImplementedError: Result depends on the sign of sign(log(sqrt(2)*cos(x)))
```

AMM doesn't appear to have posted an answer yet, so no rush in giving an implementation for this problem. My intent isn't to spoil the problem. 

I am curious though, is such a dependence on a signum of a function such as `log(sqrt(2)*cos(x))` something that can be implemented? Since `cos(pi/2) = 0`, `log(sqrt(2)*cos(x))` is not defined at `pi/2`, handling this case isn't obvious to me.
