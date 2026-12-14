# 20541: sympy.stats.sample should support objects obtained by indexing JoinRandomSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20541](https://github.com/sympy/sympy/issues/20541) |
| **State** | open |
| **Labels** | `GSoC`, `stats` |
| **Opened** | 2020-12-04 |
| **Updated** | 2020-12-04 |

## Body

Crash when I try to sample from a multivariate normal expression.

```python
import sympy
import sympy.random

X = sympy.stats.Normal('X', [0, 0], [[1, 0.1], [0.1, 1]])
next(sympy.stats.sample(X[0])
```

crash with the following trace(SymPy 1.7):
Trace for version 1.6 is available [here](https://colab.research.google.com/drive/1TK18VJYcTV1znFwzfgtXULwe49lBJqIQ?usp=sharing).

```
Traceback (most recent call last):

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/basic.py", line 1062, in _subs
    rv = fallback(self, old, new)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/basic.py", line 1039, in fallback
    rv = self.func(*args)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/tensor/indexed.py", line 158, in __new__
    raise TypeError(filldedent("""

TypeError: 
The base can only be replaced with a string, Symbol, IndexedBase or an
object with a method for getting items (i.e. an object with a
`__getitem__` method).


During handling of the above exception, another exception occurred:

Traceback (most recent call last):

  File "<ipython-input-11-840d7ac55bf8>", line 1, in <module>
    list(sympy.stats.sample(X[0]))

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/stats/rv.py", line 1093, in sample
    return sample_iter(expr, condition, size=size, library=library,

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/stats/rv.py", line 1202, in sample_iter
    expr = expr.subs(sub)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/basic.py", line 948, in subs
    rv = rv._subs(old, new, **kwargs)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/cache.py", line 74, in wrapper
    retval = func(*args, **kwargs)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/basic.py", line 1062, in _subs
    rv = fallback(self, old, new)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/core/basic.py", line 1039, in fallback
    rv = self.func(*args)

  File "/home/rikard/.local/lib/python3.8/site-packages/sympy/tensor/indexed.py", line 158, in __new__
    raise TypeError(filldedent("""

TypeError: 
The base can only be replaced with a string, Symbol, IndexedBase or an
object with a method for getting items (i.e. an object with a
`__getitem__` method).
```

It works to sample from the whole multivariate vector:

```python
list(sympy.stats.sample(X))
```

returning

```
[array([0.2260188 , 0.14658906])]
```

This way however doesn't allow sampling from an expression containing multivariate normal variables separately.
