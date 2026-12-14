# 15629: reduce method doesn't work on ufuncify functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15629](https://github.com/sympy/sympy/issues/15629) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2018-12-13 |
| **Updated** | 2019-01-25 |

## Body

```py
>>> f = ufuncify((x, y), x + y)
>>> a = np.array([1, 2, 3])
>>> f.reduce(a)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: No loop matching the specified signature and casting
was found for ufunc wrapper_module_0
```

It is supposed to work like this:

```py
>>> np.add.reduce(a)
6
```

It doesn't work with the Cython or f2py backends either (as far as I know, they don't create real ufuncs). 
