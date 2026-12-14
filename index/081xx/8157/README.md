# 8157: Non-informative error raised when computing limit of cos(n*pi)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8157](https://github.com/sympy/sympy/issues/8157) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2014-10-01 |
| **Updated** | 2015-04-17 |

## Body

I've tried the following:

``` python
n = Symbol('n', integer=True)
limit(cos(pi*n), n, oo)
```

and the error that was raised was:

```
Traceback (most recent call last):
  File "<ipython-input-46-6030098fccd9>", line 1, in <module>
    limit(cos(pi*n), n, oo)
  File "/usr/local/lib/python2.7/dist-packages/sympy/series/limits.py", line 79, in limit
    r = gruntz(e, z, z0, dir)
  File "/usr/local/lib/python2.7/dist-packages/sympy/series/gruntz.py", line 637, in gruntz
    r = limitinf(e, z)
  File "/usr/local/lib/python2.7/dist-packages/sympy/core/cache.py", line 93, in wrapper
    r = func(*args, **kw_args)
  File "/usr/local/lib/python2.7/dist-packages/sympy/series/gruntz.py", line 420, in limitinf
    c0, e0 = mrv_leadterm(e, x)
  File "/usr/local/lib/python2.7/dist-packages/sympy/core/cache.py", line 93, in wrapper
    r = func(*args, **kw_args)
  File "/usr/local/lib/python2.7/dist-packages/sympy/series/gruntz.py", line 501, in mrv_leadterm
    f, logw = rewrite(exps, Omega, x, w)
  File "/usr/local/lib/python2.7/dist-packages/sympy/series/gruntz.py", line 573, in rewrite
    raise NotImplementedError('Result depends on the sign of %s' % sig)
NotImplementedError: Result depends on the sign of I
```

which is a weird result. I am not sure what is the sign of `I` (isn't it `I`?), but anyway, I thought that this limit should simply be undefined or something similar.

