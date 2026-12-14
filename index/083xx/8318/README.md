# 8318: Support powers of sets (or give an informative error message)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8318](https://github.com/sympy/sympy/issues/8318) |
| **State** | open |
| **Labels** | `Enhancement`, `sets` |
| **Opened** | 2014-10-26 |
| **Updated** | 2019-05-28 |

## Body

If `A` is a set, normally, `A**A` means _the set of functions from `A` to `A`_. Can we support that? Now, trying that with finite sets raises a non-informative error message:

``` pytb
Traceback (most recent call last):
  File "<ipython-input-14-76e5c054045d>", line 1, in <module>
    A**A
  File "sympy/sets/sets.py", line 487, in __pow__
    if not sympify(exp).is_Integer and exp >= 0:
  File "sympy/sets/sets.py", line 1724, in __ge__
    return other.is_subset(self)
AttributeError: 'int' object has no attribute 'is_subset'
```

If we don't plan to support it, we may either raise

``` pytb
TypeError: unsupported operand type(s) for ** or pow(): 'FiniteSet' and 'FiniteSet'
```

or

``` pytb
NotImplementedError: ...
```

