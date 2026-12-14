# 20241: assuming doesn't effect limit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20241](https://github.com/sympy/sympy/issues/20241) |
| **State** | open |
| **Labels** | `assumptions`, `series` |
| **Opened** | 2020-10-10 |
| **Updated** | 2021-04-30 |

## Body

When I run the following code there is depends on sign exception but when I add context `assuming(Q.nonnegative(f))` I expect it to go away but it doesn't and  I get the same exception.
The code to reproduce is the following

```
>>> print(fed_expr.as_base_expr()
(10*log(x/(1 - x))/log(10) + 10*log(y**(f*m)*(1 - y)**(-f*m + m)/(0.909090909090909*0.166666666666667**(f*m)*0.833333333333333**(-f*m + m) + 0.0909090909090909*0.333333333333333**(f*m)*0.666666666666667**(-f*m + m)))/log(10),
 1)
>>> print(sympy.limit(fed_expr.subs(dict(y=.1)), m, 'oo'))
... exception
~/env/sympy/sympy/series/gruntz.py in rewrite(e, Omega, x, wsym)
    594         sig = sign(g.args[0], x)
    595         if sig != 1 and sig != -1:
--> 596             raise NotImplementedError('Result depends on the sign of %s' % sig)
    597     if sig == 1:
    598         wsym = 1/wsym  # if g goes to oo, substitute 1/w

NotImplementedError: Result depends on the sign of -sign(f)

>>> with assuming(Q.nonnegative(f)):
    print(sympy.limit(fed_expr.subs(dict(y=.1)), m, 'oo'))
... exception
~/env/sympy/sympy/series/gruntz.py in rewrite(e, Omega, x, wsym)
    594         sig = sign(g.args[0], x)
    595         if sig != 1 and sig != -1:
--> 596             raise NotImplementedError('Result depends on the sign of %s' % sig)
    597     if sig == 1:
    598         wsym = 1/wsym  # if g goes to oo, substitute 1/w

NotImplementedError: Result depends on the sign of -sign(f)

```
Python is Anaconda 2020.07_py37
sympy is version 1.7.dev0 git commit  f03e8d
