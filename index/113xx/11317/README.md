# 11317: from_sympy(exp(-x**2)*erf(x)).integrate(x).to_sympy() fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11317](https://github.com/sympy/sympy/issues/11317) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-06-29 |

## Body

This integral:

```
In [12]: integrate(exp(-x**2)*erf(x), x)
Out[12]: 
      2   
√π⋅erf (x)
──────────
    4     
```

Can be almost done, except the last step:

```
In [13]: from_sympy(exp(-x**2)*erf(x)).integrate(x)
Out[13]: HolonomicFunction((8*x**2 + 2)Dx + (6*x)Dx**2 + (1)Dx**3, x), f(0) = 0, f'(0) = 0, f''(0) = 2/sqrt(pi)

In [14]: _.to_sympy()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-14-d44d95e68fc6> in <module>()
----> 1 _.to_sympy()

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in to_sympy(self)
   1442         """
   1443 
-> 1444         return hyperexpand(self.to_hyper()).simplify()
   1445 
   1446     def change_ics(self, b):

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in to_hyper(self)
   1366 
   1367         if not is_hyper:
-> 1368             raise TypeError("The series is not Hypergeometric")
   1369 
   1370         a = r.listofpoly[0]

TypeError: The series is not Hypergeometric
```

Any ideas how to convert it back to sympy?

