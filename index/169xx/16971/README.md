# 16971: is_extended_real should not evaluate if sign is not known

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16971](https://github.com/sympy/sympy/issues/16971) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-06-05 |
| **Updated** | 2019-06-18 |

## Body

```python
>>> var('a', extended_positive=True)
a
>>> var('b', extended_negative=True)
b
>>> (a+b).is_extended_real
True  --> should be None because...
>>> oo-oo
nan
>>> _.is_extended_real
```

The presence of an extended reals with opposite sign should result in None.
