# 6715: Rational failure with gmpy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6715](https://github.com/sympy/sympy/issues/6715) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-02-06 |
| **Updated** | 2021-11-19 |

## Body

```
With gmpy:

In [1]: Rational(1.0, 3)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-1-ff946488079a> in <module>()
----> 1 Rational(1.0, 3)

/home/ondrej/repos/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     90         except KeyError:
     91             pass
---> 92         func_cache_it_cache[k] = r = func(*args, **kw_args)
     93         return r
     94     return wrapper

/home/ondrej/repos/sympy/sympy/core/numbers.pyc in __new__(cls, p, q)
   1047             q = S.One
   1048         else:
-> 1049             p = Rational(p)
   1050             q = Rational(q)
   1051 

/home/ondrej/repos/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     90         except KeyError:
     91             pass
---> 92         func_cache_it_cache[k] = r = func(*args, **kw_args)
     93         return r
     94     return wrapper

/home/ondrej/repos/sympy/sympy/core/numbers.pyc in __new__(cls, p, q)
   1041 
   1042                 if isinstance(p, (float, Float)):
-> 1043                     return Rational(*_as_integer_ratio(p))
   1044 
   1045             if not isinstance(p, (int, long, Rational)):

/home/ondrej/repos/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     90         except KeyError:
     91             pass
---> 92         func_cache_it_cache[k] = r = func(*args, **kw_args)
     93         return r
     94     return wrapper

/home/ondrej/repos/sympy/sympy/core/numbers.pyc in __new__(cls, p, q)
   1047             q = S.One
   1048         else:
-> 1049             p = Rational(p)
   1050             q = Rational(q)
   1051 

/home/ondrej/repos/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     90         except KeyError:
     91             pass
---> 92         func_cache_it_cache[k] = r = func(*args, **kw_args)
     93         return r
     94     return wrapper

/home/ondrej/repos/sympy/sympy/core/numbers.pyc in __new__(cls, p, q)
   1044 
   1045             if not isinstance(p, (int, long, Rational)):
-> 1046                 raise TypeError('invalid input: %s' % p)
   1047             q = S.One
   1048         else:

TypeError: invalid input: 1



Without:

>>> Rational(1.0, 3)
1/3


This is a cause of failures reported by Travis-CI with gmpy turned on, see https://github.com/sympy/sympy/pull/1756
```

Original issue for #6715: http://code.google.com/p/sympy/issues/detail?id=3616
Original author: https://code.google.com/u/104039945248245758823/

