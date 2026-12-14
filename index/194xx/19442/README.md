# 19442: Non-existent bi-directional limit gives ValueError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19442](https://github.com/sympy/sympy/issues/19442) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2020-05-27 |
| **Updated** | 2021-11-05 |

## Body

When you try to find the bi-directional limit where the limit doesn't exist, you get this:
```python
>>> sympy.limit(1/x, x, 0, '-')
-oo
>>> sympy.limit(1/x, x, 0, '+-')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Program Files\Python37\lib\site-packages\sympy\series\limits.py", line 70, in limit
    return Limit(e, z, z0, dir).doit(deep=False)
  File "C:\Program Files\Python37\lib\site-packages\sympy\series\limits.py", line 258, in doit
    % (l, r))
ValueError: The limit does not exist since left hand limit = -oo and right hand limit = oo
```

Shouldn't it return Indeterminate or `NaN` instead of throwing an error? 

It'd be much better that way.
