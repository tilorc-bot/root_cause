# 11323: Can holonomic functions be extended to multiple variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11323](https://github.com/sympy/sympy/issues/11323) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-07-30 |

## Body

Currently that doesn't work:

```
In [90]: from_sympy(x, x)
Out[90]: HolonomicFunction((-1) + (x)Dx, x), f(0) = 0

In [91]: var("a")
Out[91]: a

In [92]: from_sympy(a*x, x)
---------------------------------------------------------------------------
CoercionFailed                            Traceback (most recent call last)
<ipython-input-92-c6f1dcfd4193> in <module>()
----> 1 from_sympy(a*x, x)

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in from_sympy(func, x, initcond, x0)
   1665 
   1666     # try to convert if the function is polynomial or rational
-> 1667     solpoly = _convert_poly_rat(func, x, initcond=initcond, x0=x0)
   1668     if solpoly:
   1669         return solpoly

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in _convert_poly_rat(func, x, initcond, x0)
   1919     if ispoly:
   1920         # differential equation satisfied by polynomial
-> 1921         sol = func * Dx - func.diff()
   1922         sol = _normalize(sol.listofpoly, sol.parent, negative=False)
   1923 

/home/certik/repos/sympy/sympy/core/decorators.pyc in __sympifyit_wrapper(a, b)
     75                 if not hasattr(b, '_op_priority'):
     76                     b = sympify(b, strict=True)
---> 77                 return func(a, b)
     78             except SympifyError:
     79                 return retval

/home/certik/repos/sympy/sympy/core/decorators.pyc in binary_op_wrapper(self, other)
    115                         pass
    116                     else:
--> 117                         return f(self)
    118             return func(self, other)
    119         return binary_op_wrapper

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in __rmul__(self, other)
    219 
    220             if not isinstance(other, self.parent.base.dtype):
--> 221                 other = (self.parent.base).from_sympy(sympify(other))
    222 
    223             sol = []

/home/certik/repos/sympy/sympy/polys/domains/old_polynomialring.pyc in from_sympy(self, a)
    247 
    248         for k, v in rep.items():
--> 249             rep[k] = self.dom.from_sympy(v)
    250 
    251         return self(rep)

/home/certik/repos/sympy/sympy/polys/domains/pythonrationalfield.pyc in from_sympy(self, a)
     39             return PythonRational(int(p), int(q))
     40         else:
---> 41             raise CoercionFailed("expected `Rational` object, got %s" % a)
     42 
     43     def from_ZZ_python(K1, a, K0):

CoercionFailed: expected `Rational` object, got a
```

I don't know if this could be made to work or not, but we should investigate this, and either implement it, or document why it can't be done.

