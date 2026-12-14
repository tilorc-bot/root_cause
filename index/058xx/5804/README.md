# 5804: integrate(cos(x)**(2*n), (x, 0, 2*pi)) traceback

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5804](https://github.com/sympy/sympy/issues/5804) |
| **State** | open |
| **Labels** | `Bug`, `Performance`, `imported`, `integrals` |
| **Opened** | 2011-09-27 |
| **Updated** | 2022-05-22 |

## Body

```
In [1]: integrate(cos(x)**(2*n), (x, 0, 2*pi))
ERROR: An unexpected error occurred while tokenizing input
The following traceback may be corrupted or invalid
The error message is: ('EOF in multi-line statement', (17, 0))

---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/Users/aaronmeurer/Documents/python/sympy/sympy/<ipython-input-1-7d9313629fd2> in <module>()
----> 1 integrate(cos(x)**(2*n), (x, 0, 2*pi))

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/utilities/decorator.pyc in threaded_func(expr, *args, **kwargs)
     23                                       func(expr.rhs, *args, **kwargs))
     24             else:
---> 25                 return func(expr, *args, **kwargs)
     26 
     27     return threaded_func

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/integrals/integrals.py in integrate(*args, **kwargs)
    845 
    846     if isinstance(integral, Integral):
--> 847         return integral.doit(deep = False)
    848     else:
    849         return integral

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    362                 continue
    363 
--> 364             antideriv = self._eval_integral(function, xab[0])
    365 
    366             if antideriv is None:

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x)
    579 
    580             # g(x) = Mul(trig)

--> 581             h = trigintegrate(g, x)
    582             if h is not None:
    583                 parts.append(coeff * h)

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/integrals/trigonometry.pyc in trigintegrate(f, x)
    151                     #  | cos (x)

    152                     # /

--> 153                     res= cos_pow_integrate(m,x)
    154                 else:
    155                     # n < 0 , |m| > |n|


/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/integrals/trigonometry.pyc in cos_pow_integrate(n, x)
    236         #

    237 
--> 238         return Rational(1,n)*sin(x)*cos(x)**(n-1)+Rational(n-1,n)*cos_pow_integrate(n-2,x)
    239 
    240     if n < 0:

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     88         except KeyError:
     89             pass
---> 90         func_cache_it_cache[k] = r = func(*args, **kw_args)
     91         return r
     92     return wrapper

/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/numbers.py in __new__(cls, p, q)
    556             p = p.p
    557         p = int(p)
--> 558         q = int(q)
    559         if q == 0:
    560             if p == 0:

TypeError: int() argument must be a string or a number, not 'Mul'

cos_pow_integrate should recognize that the power is symbolic and either pass it on to the next method, or return the result in terms of symbolic combinatorial functions.
```

Original issue for #5804: http://code.google.com/p/sympy/issues/detail?id=2705
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

