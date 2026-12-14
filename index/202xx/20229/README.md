# 20229: rsolve cannot solve decrease by factor algorithm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20229](https://github.com/sympy/sympy/issues/20229) |
| **State** | open |
| **Labels** | `solvers.rsolve` |
| **Opened** | 2020-10-08 |
| **Updated** | 2022-05-29 |

## Body

Python 3
Sympy version: 1.5.1

I am attempting to use rsolve decrease by factor algorithm, but it releases an error. How can rsolve be used correctly? Or this feature is not supported yet?

`s = rsolve(2*f(n/2)+n-f(n), f(n))`

---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-12-71e226bd3265> in <module>
----> 1 s = rsolve(2*f(n/2)+n-f(n), f(n))

~\Anaconda3\lib\site-packages\sympy\solvers\recurr.py in rsolve(f, y, init)
    736                     else:
    737                         raise ValueError(
--> 738                             "'%s(%s + k)' expected, got '%s'" % (y.func, n, h))
    739                 else:
    740                     raise ValueError(

ValueError: 'f(n + k)' expected, got 'f(n/2)'


