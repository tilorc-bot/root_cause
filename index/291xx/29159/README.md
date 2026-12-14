# 29159: Comparison using custom function with log argument causes "Invalid NaN comparison" error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29159](https://github.com/sympy/sympy/issues/29159) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-13 |
| **Updated** | 2026-02-16 |

## Body

Use case (with Python 3.13 and sympy 1.14.0):

```python
>>> from sympy import *
>>> n = symbols('n')
>>> T = Function('T')
>>> T(n*log(n)).equals(T(n))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 746, in equals
    constant = diff.is_constant(simplify=False, failing_number=True)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 666, in is_constant
    if b is not None and b is not S.NaN and b.equals(a) is False:
                                            ^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 730, in equals
    diff = factor_terms(simplify(self - other), radical=True)
                        ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/simplify/simplify.py", line 603, in simplify
    original_expr = expr = collect_abs(signsimp(expr))
                                       ^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/simplify/simplify.py", line 406, in signsimp
    e = sub_post(sub_pre(e))
                 ^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/simplify/cse_opts.py", line 30, in sub_pre
    for a in sorted(e.atoms(Add), key=default_sort_key):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/sorting.py", line 127, in default_sort_key
    return item.sort_key(order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 136, in sort_key
    args = expr.as_ordered_terms(order=order)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 1135, in as_ordered_terms
    terms, gens = self.as_terms()
                  ^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 1191, in as_terms
    gens = sorted(gens, key=default_sort_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/decorators.py", line 236, in _func
    return func(self, other)
           ^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/expr.py", line 365, in __lt__
    return StrictLessThan(self, other)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/jonatan/.local/lib/python3.12/site-packages/sympy/core/relational.py", line 843, in __new__
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison
```

I was expecting a `False` or `None` instead of an error. Any leads?

