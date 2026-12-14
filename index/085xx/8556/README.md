# 8556: cannot combine reals and indefinite limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8556](https://github.com/sympy/sympy/issues/8556) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-12-03 |
| **Updated** | 2014-12-03 |

## Body

I think the title is the problem I am having, but I'm not sure.  The code I try to run in ipython is

``` python
from sympy import *
init_session(quiet=True)
init_printing()
R,T,v,a,b = symbols('R T v a b', real = True)
p = R*T/(v-b)-a/(v*(v+b)+b*(v-b))
alphaR = 1/(R*T)*integrate(R*T/v-p,(v,oo,v))
```

and the result is at the end

Things I have tried:
A) Without the `real = True`, but I simplification was choking, and figured that it was partly because of the variable type flags.  Ultimately R,T,v,a,b are all positive reals.
B) Do the integration without the real=True, and then substitute variables that are positive reals prior to simplification - I couldn't figure out how to do this properly

```
IPython console for SymPy 0.7.6 (Python 2.7.6-32-bit) (ground types: python)

---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-1-3f5a032c8d5f> in <module>()
      4 R,T,v,a,b = symbols('R T v a b', real = True)
      5 p = R*T/(v-b)-a/(v*(v+b)+b*(v-b))
----> 6 alphaR = 1/(R*T)*integrate(R*T/v-p,(v,oo,v))

C:\Miniconda\lib\site-packages\sympy\utilities\decorator.pyc in threaded_func(expr, *args, **kwargs)
     33                                       func(expr.rhs, *args, **kwargs))
     34             else:
---> 35                 return func(expr, *args, **kwargs)
     36 
     37     return threaded_func

C:\Miniconda\lib\site-packages\sympy\integrals\integrals.pyc in integrate(*args, **kwargs)
   1230     if isinstance(integral, Integral):
   1231         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1232                              risch=risch, manual=manual)
   1233     else:
   1234         return integral

C:\Miniconda\lib\site-packages\sympy\integrals\integrals.pyc in doit(self, **hints)
    465                 and not function.is_Poly and \
    466                     (xab[1].has(oo, -oo) or xab[2].has(oo, -oo)):
--> 467                 ret = try_meijerg(function, xab)
    468                 if ret is not None:
    469                     function = ret

C:\Miniconda\lib\site-packages\sympy\integrals\integrals.pyc in try_meijerg(function, xab)
    442                     x, a, b = xab
    443                     try:
--> 444                         res = meijerint_definite(function, x, a, b)
    445                     except NotImplementedError:
    446                         from sympy.integrals.meijerint import _debug

C:\Miniconda\lib\site-packages\sympy\integrals\meijerint.pyc in meijerint_definite(f, x, a, b)
   1763 
   1764     if a == oo:
-> 1765         return -meijerint_definite(f, x, b, oo)
   1766 
   1767     if (a, b) == (0, oo):

TypeError: bad operand type for unary -: 'NoneType'
```

