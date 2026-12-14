# 11640: Should Interval(-oo, oo) return S.Reals?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11640](https://github.com/sympy/sympy/issues/11640) |
| **State** | open |
| **Labels** | `Needs Decision`, `sets` |
| **Opened** | 2016-09-21 |
| **Updated** | 2019-06-02 |

## Body

This seems confusing:

```
In [3]: Interval(-oo, oo) == S.Reals
Out[3]: True

In [4]: Interval(-oo, oo) is S.Reals
Out[4]: False
```

I suppose the advantage is that the object created with Interval actually prints like an Interval. But it seems like it could be problematic to have S.Reals be a singleton, but not be identical to an object that it is equal to. But then again, maybe it isn't a real problem. 

