# 23835: Gruntz sign function, imaginary number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23835](https://github.com/sympy/sympy/issues/23835) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2022-07-26 |
| **Updated** | 2024-07-11 |

## Body

`G = (-2*sqrt(5)*(-1 + sqrt(5))*(1/2 - sqrt(5)/2)**k/5 - 2*sqrt(5)*(1/2 + sqrt(5)/2)**k*(1 + sqrt(5))/5)/(-2*sqrt(5)*(-1 + sqrt(5))*(1/2 - sqrt(5)/2)**k/5 + (-1 + sqrt(5))*(1/2 - sqrt(5)/2)**k*(sqrt(5)/5 + 1) - 2*sqrt(5)*(1/2 + sqrt(5)/2)**k*(1 + sqrt(5))/5 + (-1 + sqrt(5)/5)*(1/2 + sqrt(5)/2)**k*(1 + sqrt(5)))`

I'm trying to compute gruntz(G, sympify("k"), oo)---error + trace below. The result should be 1/GoldenRatio. What would need to change for this limit to go through? Is the issue that _log(-1/2 + sqrt(5)/2) + I*pi_ is a complex number? I noticed a comment in the code:

```
    # For limits of complex functions, the algorithm would have to be
    # improved, or just find limits of Re and Im components separately.
```

Would finding these limits separately make the limit go through and how much work would it be to treat these components separately? Thanks!

```
Traceback (most recent call last):
  File "file.py", line 23, in <module>
    gruntz(sympify(Gexpr), sympify("k"), sympify(oo))
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/series/gruntz.py", line 709, in gruntz
    r = limitinf(e0, z)
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/series/gruntz.py", line 452, in limitinf
    c0, e0 = mrv_leadterm(e, x)
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/series/gruntz.py", line 545, in mrv_leadterm
    f, logw = rewrite(exps, Omega, x, w)
  File "/home/user/mambaforge/envs/sage/lib/python3.9/site-packages/sympy/series/gruntz.py", line 630, in rewrite
    raise NotImplementedError('Result depends on the sign of %s' % sig)
NotImplementedError: Result depends on the sign of sign(log(-1/2 + sqrt(5)/2) + I*pi)
```
