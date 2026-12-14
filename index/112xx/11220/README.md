# 11220: `.is_finite` doesn't work for sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11220](https://github.com/sympy/sympy/issues/11220) |
| **State** | open |
| **Labels** | `assumptions`, `sets` |
| **Opened** | 2016-06-10 |
| **Updated** | 2019-03-16 |

## Body

At present there seems to be a confusing naming convention: `is_finite` vs `is_FiniteSet`.

```
 from sympy import FiniteSet
 f = FiniteSet(1)
```

Now `f.is_finite` returns `None` while `f.is_FiniteSet` returns `True`.  Presumably `is_finite` was originally meant for numbers, but it seems like they should be synonymous for sets, or at least throw a warning saying that you probably want `is_FiniteSet`.  Also, why is there a mix of `is_`lower case and `is_`CamelCase functions?  I don't quite understand the naming convention.

