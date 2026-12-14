# 15511: taylor_term returns invalid result on functions like sin(f(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15511](https://github.com/sympy/sympy/issues/15511) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2018-11-19 |
| **Updated** | 2019-01-25 |

## Body

I run the following code:

~~~~
In [12]: A = sin(x**2 + 2*x)
In [13]: A.taylor_term(4, x)
Out[13]: 0
~~~~

The correct answer here is `-2x**4`, not `0`.

By the way, `series()` work well here:

~~~~
In [23]: series(A, n=5)
Out[23]: 
              3               
       2   4⋅x       4    ⎛ 5⎞
2⋅x + x  - ──── - 2⋅x  + O⎝x ⎠
            3                 
~~~~
