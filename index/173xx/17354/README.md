# 17354: Error when simplifying Max-relation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17354](https://github.com/sympy/sympy/issues/17354) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2019-08-06 |
| **Updated** | 2019-10-26 |

## Body

When investigating #13552 I found the following (maybe not related to the original issue, but this is a minimal example of failing simplification of the generated `Piecewise`).
```
In [27]: Max(y/(x - 1), y/(x + 1)) >= 0

In [28]: _.simplify()
Traceback (most recent call last):

  File "<ipython-input-28-20cad44b6496>", line 1, in <module>
    _.simplify()

  File "/nobackup/data/sympy/sympy/core/expr.py", line 3546, in simplify
    return simplify(self, **kwargs)

  File "/nobackup/data/sympy/sympy/simplify/simplify.py", line 552, in simplify
    return _eval_simplify(**kwargs)

  File "/nobackup/data/sympy/sympy/core/relational.py", line 292, in _eval_simplify
    elif dif.equals(0):  # XXX this is expensive

  File "/nobackup/data/sympy/sympy/core/expr.py", line 759, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)

  File "/nobackup/data/sympy/sympy/core/expr.py", line 683, in is_constant
    simultaneous=True)

  File "/nobackup/data/sympy/sympy/core/basic.py", line 998, in subs
    return rv.xreplace(reps)

  File "/nobackup/data/sympy/sympy/core/basic.py", line 1192, in xreplace
    value, _ = self._xreplace(rule)

  File "/nobackup/data/sympy/sympy/core/basic.py", line 1214, in _xreplace
    return self.func(*args), True

  File "/nobackup/data/sympy/sympy/functions/elementary/miscellaneous.py", line 349, in __new__
    args = frozenset(cls._new_args_filter(args))

  File "/nobackup/data/sympy/sympy/functions/elementary/miscellaneous.py", line 522, in _new_args_filter
    raise ValueError("The argument '%s' is not comparable." % arg)

ValueError: The argument 'zoo' is not comparable.
```
