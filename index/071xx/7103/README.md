# 7103: diophantine((x*y+x*z+y*z)**2 - 4*x*y*z*(x+y+z)) not implemented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7103](https://github.com/sympy/sympy/issues/7103) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2013-09-04 |
| **Updated** | 2019-08-05 |

## Body

```
In [10]: diophantine((x*y+x*z+y*z)**2 - 4*x*y*z*(x+y+z))
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
/auto/nest/nest/u/ondrej/repos/sympy/<ipython-input-10-8d55085e1146> in <module>()
----> 1 diophantine((x*y+x*z+y*z)**2 - 4*x*y*z*(x+y+z))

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

Original issue for #7103: http://code.google.com/p/sympy/issues/detail?id=4004
Original author: https://code.google.com/u/104039945248245758823/

