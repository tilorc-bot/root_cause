# 7653: Wrong result in `is_subset`.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7653](https://github.com/sympy/sympy/issues/7653) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2014-06-27 |
| **Updated** | 2019-05-28 |

## Body

We have the code for `is_subset` as:

```
def is_subset(self, other):
    if isinstance(other, Set):
        return self.intersect(other) == self
    else:
        raise ValueError("Unknown argument '%s'" % other)
```

Here `==` checks for structural equivalence and not for mathematical
equivalence of the sets. This can produce wrong results like:

```
In [14]: S.Reals.is_subset(Interval(-oo, oo))
Out[14]: False
```

