# 26860: `vector_integrate` and `ImplicitRegion` - only equalities are currently supported

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26860](https://github.com/sympy/sympy/issues/26860) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-25 |
| **Updated** | 2024-07-25 |

## Body

```py
from sympy import *
from sympy.vector import vector_integrate, ImplicitRegion
var("x, y")
region = ImplicitRegion((x, y), Eq(x**2 + y**2, 4))
# compute perimeter
vector_integrate(1, region)
# 4*pi
```


```py
region = ImplicitRegion((x, y), x**2 + y**2 <= 4)
# compute area
vector_integrate(1, region)
```

```text
---------------------------------------------------------------------------
PolynomialError                           Traceback (most recent call last)
Cell In[2], line 5
      3 var("x, y")
      4 region = ImplicitRegion((x, y), x**2 + y**2 <= 4)
----> 5 vector_integrate(1, region)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/vector/integrals.py:195](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/vector/integrals.py#line=194), in vector_integrate(field, *region)
    192     return ParametricIntegral(field, region[0])
    194 if isinstance(region[0], ImplicitRegion):
--> 195     region = parametric_region_list(region[0])[0]
    196     return vector_integrate(field, region)
    198 if isinstance(region[0], GeometryEntity):

File [/usr/lib/python3.12/functools.py:909](http://localhost:8888/usr/lib/python3.12/functools.py#line=908), in singledispatch.<locals>.wrapper(*args, **kw)
    905 if not args:
    906     raise TypeError(f'{funcname} requires at least '
    907                     '1 positional argument')
--> 909 return dispatch(args[0].__class__)(*args, **kw)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/vector/parametricregion.py:179](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/vector/parametricregion.py#line=178), in _(obj, parameters)
    177 @parametric_region_list.register(ImplicitRegion) # type: ignore
    178 def _(obj, parameters=('t', 's')):
--> 179     definition = obj.rational_parametrization(parameters)
    180     bounds = []
    182     for i in range(len(obj.variables) - 1):
    183         # Each parameter is replaced by its tangent to simplify intergation

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/vector/implicitregion.py:391](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/vector/implicitregion.py#line=390), in ImplicitRegion.rational_parametrization(self, parameters, reg_point)
    344 """
    345 Returns the rational parametrization of implicit region.
    346 
   (...)
    388 
    389 """
    390 equation = self.equation
--> 391 degree = self.degree
    393 if degree == 1:
    394     if len(self.variables) == 1:

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/vector/implicitregion.py:76](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/vector/implicitregion.py#line=75), in ImplicitRegion.degree(self)
     74 @property
     75 def degree(self):
---> 76     return total_degree(self.equation)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py:4752](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py#line=4751), in total_degree(f, *gens)
   4750     if f.is_Poly:
   4751         gens = gens or f.gens
-> 4752     rv = Poly(p, gens).total_degree()
   4754 return Integer(rv)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py:186](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py#line=185), in Poly.__new__(cls, rep, *gens, **args)
    184     return cls._from_poly(rep, opt)
    185 else:
--> 186     return cls._from_expr(rep, opt)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py:315](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/polys/polytools.py#line=314), in Poly._from_expr(cls, rep, opt)
    312 @classmethod
    313 def _from_expr(cls, rep, opt):
    314     """Construct a polynomial from an expression. """
--> 315     rep, opt = _dict_from_expr(rep, opt)
    316     return cls._from_dict(rep, opt)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/polys/polyutils.py:374](http://localhost:8888/lab/tree/envs/plot/lib/python3.12/site-packages/sympy/polys/polyutils.py#line=373), in _dict_from_expr(expr, opt)
    372 if opt.expand is not False:
    373     if not isinstance(expr, (Expr, Eq)):
--> 374         raise PolynomialError('expression must be of type Expr')
    375     expr = expr.expand()
    376     # TODO: Integrate this into expand() itself

PolynomialError: expression must be of type Expr
```
