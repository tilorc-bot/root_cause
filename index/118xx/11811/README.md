# 11811: N-dim array: nested N-dim array in list not properly created

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11811](https://github.com/sympy/sympy/issues/11811) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-11-05 |
| **Updated** | 2019-03-13 |

## Body

```python
In [10]: M = Array([[1,2], [3,4]])

In [11]: M2 = Array([M])

In [12]: M2.shape
Out[12]: (1, 4)

In [13]: M2
Out[13]: [[1, 2, 3, 4]]
```

`M2` should rather be `[[[1, 2], [3, 4]]]`.
