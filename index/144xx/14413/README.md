# 14413: trigsimp with combined method throws error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14413](https://github.com/sympy/sympy/issues/14413) |
| **State** | open |
| **Labels** | `floats`, `simplify` |
| **Opened** | 2018-03-07 |
| **Updated** | 2019-02-26 |

## Body

While using the default method of `trigsimp` works fine, `combined` throws an error:

```python
from sympy import trigsimp, symbols, cos
x = symbols('x')
y = 0.5*cos(x)**3 + 0.5*cos(x)**2 + cos(x)
trigsimp(y, method='combined')
```

throws

```
CoercionFailed                            Traceback (most recent call last)
<ipython-input-1-21f73ba6e6c0> in <module>()
      2 x = symbols('x')
      3 y = 0.5*cos(x)**3 + 0.5*cos(x)**2 + cos(x)
----> 4 trigsimp(y, method='combined')

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/simplify/trigsimp.py in trigsimp(expr, **opts)
    511                    }[method]
    512 
--> 513     return trigsimpfunc(expr)
    514 
    515 

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/simplify/trigsimp.py in <lambda>(x)
    507         'groebner': (lambda x: groebnersimp(x, **opts)),
    508         'combined': (lambda x: futrig(groebnersimp(x,
--> 509                                polynomial=True, hints=[2, tan]))),
    510         'old': lambda x: trigsimp_old(x, **opts),
    511                    }[method]

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/simplify/trigsimp.py in groebnersimp(ex, **opts)
    500         if not isinstance(new, Expr):
    501             return new
--> 502         return trigsimp_groebner(new, **opts)
    503 
    504     trigsimpfunc = {

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/simplify/trigsimp.py in trigsimp_groebner(expr, hints, quick, order, polynomial)
    420         return ratsimpmodprime(
    421             expr, list(G), order=order, gens=freegens+gens,
--> 422             quick=quick, domain=ZZ, polynomial=polynomial).subs(subs)
    423 
    424 

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/simplify/ratsimp.py in ratsimpmodprime(expr, G, *gens, **args)
     70 
     71     try:
---> 72         polys, opt = parallel_poly_from_expr([num, denom] + G, *gens, **args)
     73     except PolificationFailed:
     74         return expr

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/polys/polytools.py in parallel_poly_from_expr(exprs, *gens, **args)
   4264     """Construct polynomials from expressions. """
   4265     opt = options.build_options(gens, args)
-> 4266     return _parallel_poly_from_expr(exprs, opt)
   4267 
   4268 

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/polys/polytools.py in _parallel_poly_from_expr(exprs, opt)
   4343         opt.domain, coeffs_list = construct_domain(coeffs_list, opt=opt)
   4344     else:
-> 4345         coeffs_list = list(map(domain.from_sympy, coeffs_list))
   4346 
   4347     for k in lengths:

~/anaconda3/envs/measurement/lib/python3.6/site-packages/sympy/polys/domains/gmpyintegerring.py in from_sympy(self, a)
     37             return GMPYInteger(int(a))
     38         else:
---> 39             raise CoercionFailed("expected an integer, got %s" % a)
     40 
     41     def from_FF_python(K1, a, K0):

CoercionFailed: expected an integer, got 0.500000000000000
```

Versions:

```
➜  ~ python --version
Python 3.6.4 :: Anaconda, Inc.
```

```
In [1]: import sympy
In [2]: sympy.__version__
Out[2]: '1.1.1'
```


