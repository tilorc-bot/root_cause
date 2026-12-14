# 9791: Substitution of Indexed expressions does not seem to work well with `simulataneous=True`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9791](https://github.com/sympy/sympy/issues/9791) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2015-08-08 |
| **Updated** | 2019-03-21 |

## Body

For simple substitution operation on expressions involving indexed objects from the tensor module, like

``` Py
from sympy import *
a = IndexedBase('a')
b = IndexedBase('b')
i = symbols('i')
expr = a[i]
expr.subs({a: b})
```

would work fine. However, doing

``` Py
expr.subs({a: b}, simultaneous=True)
```

will give an error of

```
Traceback (most recent call last):
  File "/usr/local/lib/python3.4/site-packages/sympy/core/cache.py", line 91, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/usr/local/Cellar/python3/3.4.3_2/Frameworks/Python.framework/Versions/3.4/lib/python3.4/functools.py", line 472, in wrapper
    result = user_function(*args, **kwds)
  File "/usr/local/lib/python3.4/site-packages/sympy/core/basic.py", line 1006, in _subs
    rv = fallback(self, old, new)
  File "/usr/local/lib/python3.4/site-packages/sympy/core/basic.py", line 983, in fallback
    rv = self.func(*args)
  File "/usr/local/lib/python3.4/site-packages/sympy/tensor/indexed.py", line 146, in __new__
    Indexed expects string, Symbol or IndexedBase as base."""))
TypeError: 
Indexed expects string, Symbol or IndexedBase as base.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.4/site-packages/sympy/core/basic.py", line 883, in subs
    rv = rv._subs(old, d*m, **kwargs)
  File "/usr/local/lib/python3.4/site-packages/sympy/core/cache.py", line 93, in wrapper
    retval = func(*args, **kwargs)
  File "/usr/local/lib/python3.4/site-packages/sympy/core/basic.py", line 1006, in _subs
    rv = fallback(self, old, new)
  File "/usr/local/lib/python3.4/site-packages/sympy/core/basic.py", line 983, in fallback
    rv = self.func(*args)
  File "/usr/local/lib/python3.4/site-packages/sympy/tensor/indexed.py", line 146, in __new__
    Indexed expects string, Symbol or IndexedBase as base."""))
TypeError: 
Indexed expects string, Symbol or IndexedBase as base.
```

Any idea about how this could be fixed will be appreciated! Thank you!

