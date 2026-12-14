# 11175: is_zero_dimensional bug

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11175](https://github.com/sympy/sympy/issues/11175) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-05-28 |
| **Updated** | 2019-03-16 |

## Body

```
In [5]: is_zero_dimensional([x**2 + 2/y - 2, x + y - 3])
Out[5]: False

In [6]: solve([x**2 + 2/y - 2, x + y - 3])
Out[6]: [{x: 1, y: 2}, {x: 1 + √5, y: -√5 + 2}, {x: -√5 + 1, y: 2 + √5}]
```

`is_zero_dimensional` should return True, in this case, since this system has finite solution.

