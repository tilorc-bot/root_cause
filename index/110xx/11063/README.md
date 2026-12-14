# 11063: Some wrong answers from rsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11063](https://github.com/sympy/sympy/issues/11063) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.rsolve` |
| **Opened** | 2016-04-29 |
| **Updated** | 2016-04-29 |

## Body

From https://stackoverflow.com/questions/36905146/is-it-possible-to-find-the-close-form-solution-of-following-recurrence-relation

``` py
>>> from sympy import *
>>> F=Function('F')
>>> t=symbol('t')
>>> n=Symbol('n')
>>> f=F(n+1,t)-F(n,2*t)
>>> rsolve(f,F(n,t),{F(0,t):t})
t
>>> y=Symbol('y')
>>> f=F(n+1,y,t)-F(n,y+1,y*t)
>>> rsolve(f,F(n,y,t),{F(0,y,t):t})
t 
```

Both answers are wrong (the correct answers are `2**n*t` and `t*rf(y, n+1)`). A simple substitution in each case shows that `t` isn't even right as a trivial solution.

