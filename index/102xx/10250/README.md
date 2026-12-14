# 10250: nsolve: NameError: global name 'Derivative' is not defined

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10250](https://github.com/sympy/sympy/issues/10250) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2015-12-12 |
| **Updated** | 2020-03-08 |

## Body

``` python

f = 2*x/(3+log((Abs(x-1)))-log((Abs(x-3))))

>>> nsolve(f.diff(), x, 0)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/solvers/solvers.py", line 2480, in nsolve

    return findroot(f, x0, **kwargs)

  File "/base/data/home/apps/s~sympy-live-hrd/45.380685391411058699/sympy/sympy/mpmath/calculus/optimization.py", line 928, in findroot

    fx = f(*x0)
  File "<string>", line 1, in <lambda>

NameError: global name 'Derivative' is not defined
```

