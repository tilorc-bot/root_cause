# 15267: Pretty printer not working for arrays of rank 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15267](https://github.com/sympy/sympy/issues/15267) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2018-09-19 |
| **Updated** | 2018-09-22 |

## Body


```python
In [3]: a = Array([], shape=())

In [4]: a
Out[4]: ---------------------------------------------------------------------------

IndexError: list index out of range
```

Check the tensor printers as well.
