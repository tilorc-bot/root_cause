# 4842: Make a subs() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4842](https://github.com/sympy/sympy/issues/4842) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2009-12-04 |
| **Updated** | 2019-04-24 |

## Body

```
The following should work:

In [8]: s = x*pi

In [9]: s.subs(x, range(10))
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)

/Users/aaronmeurer/Documents/Python/sympy/sympy/<ipython console> in <module>()

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.pyc in subs(self, *args)
   1079         elif len(args) == 2:
   1080             old, new = args
-> 1081             return self._subs_old_new(old, new)
   1082         else:
   1083             raise TypeError("subs accepts either 1 or 2 arguments")

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/cache.pyc in wrapper(*args, **kw_args)
     80             k = args
     81         try:
---> 82             return func_cache_it_cache[k]
     83         except KeyError:
     84             pass

TypeError: unhashable type: 'list'

It is easy to vectorize a function, just add the decorator to the top of the function def, like with expand().  

Also, do you think we should have a dummy function subs() that calls the subs method, like we do with N() for 
evalf?

In [10]: subs(s, {x:12})
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)

/Users/aaronmeurer/Documents/Python/sympy/sympy/<ipython console> in <module>()

NameError: name 'subs' is not defined
```

Original issue for #4842: http://code.google.com/p/sympy/issues/detail?id=1743
Original author: https://code.google.com/u/asmeurer@gmail.com/

