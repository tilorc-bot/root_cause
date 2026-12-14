# 27143: NotImplementedError: limit of derivative of undefined function to a symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27143](https://github.com/sympy/sympy/issues/27143) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2024-10-07 |
| **Updated** | 2026-07-31 |

## Body

```
x = Symbol('x')
a = Symbol('a')
f = Function('f')
limit(f(x).diff(x), x, a)
```
crashes with
```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File ".../sympy/series/limits.py", line 64, in limit
    return Limit(e, z, z0, dir).doit(deep=False)
  File ".../sympy/series/limits.py", line 375, in doit
    r = gruntz(e, z, z0, dir)
  File ".../sympy/series/gruntz.py", line 732, in gruntz
    r = limitinf(e0, z)
  File ".../sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File ".../sympy/series/gruntz.py", line 452, in limitinf
    c0, e0 = mrv_leadterm(e, x)
  File ".../sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File ".../sympy/series/gruntz.py", line 535, in mrv_leadterm
    Omega, exps = mrv(e, x)
  File ".../sympy/series/gruntz.py", line 319, in mrv
    raise NotImplementedError(
NotImplementedError: Don't know how to calculate the mrv of 'Subs(Derivative(f(_p), _p), _p, a + 1/_p)'
```

Note, limit to a constant works fine
```
>>> limit(f(x).diff(x), x, 0)
Subs(Derivative(f(xi), xi), xi, 0)
```

