# 7104: diophantine(x**3-4*x*y**2+y**3-1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7104](https://github.com/sympy/sympy/issues/7104) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2013-09-04 |
| **Updated** | 2019-04-17 |

## Body

```
In [30]: diophantine(x**3-4*x*y**2+y**3-1)
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
/auto/nest/nest/u/ondrej/repos/sympy/<ipython-input-30-3e11288d858c> in <module>()
----> 1 diophantine(x**3-4*x*y**2+y**3-1)

/auto/nest/nest/u/ondrej/repos/sympy/sympy/solvers/diophantine.py in diophantine(eq, param)
     59         base = term[0]
     60 
---> 61         var_t, jnk, eq_type = classify_diop(base)
     62         solution = diop_solve(base, param)
     63 

/auto/nest/nest/u/ondrej/repos/sympy/sympy/solvers/diophantine.py in classify_diop(eq)
    221 
    222     else:
--> 223         raise NotImplementedError("Still not implemented")
    224 
    225     return var, coeff, diop_type

NotImplementedError: Still not implemented
```

Original issue for #7104: http://code.google.com/p/sympy/issues/detail?id=4005
Original author: https://code.google.com/u/104039945248245758823/

