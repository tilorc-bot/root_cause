# 5662: AssocOp._eval_template_is_attr is wrong or misused

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5662](https://github.com/sympy/sympy/issues/5662) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-07-15 |
| **Updated** | 2021-11-19 |

## Body

```
This returns True if all elements have the property, False if at least one has the property set to False and all others have either True/False, and None if at least one element has the property set to None.

This is either not right or not used correctly. e.g.

In [5]: x = Symbol('x', real=True, bounded=False)
In [7]: (x*sin(1/x**2)).is_bounded
Out[7]: False # Wrong?

In [8]: k = Symbol('k', integer=True)
In [9]: (k/3).is_integer
Out[9]: False # Wrong if k=3

On the other hand changing the function to return True if all elements have the property and None otherwise introduces lots of test failures.
```

Original issue for #5662: http://code.google.com/p/sympy/issues/detail?id=2563
Original author: https://code.google.com/u/104531927090589914088/
Original owner: https://code.google.com/u/104531927090589914088/

