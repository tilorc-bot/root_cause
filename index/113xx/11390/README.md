# 11390: Order of Indexed not properly recognized

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11390](https://github.com/sympy/sympy/issues/11390) |
| **State** | open |
| **Labels** | `series`, `tensor` |
| **Opened** | 2016-07-13 |
| **Updated** | 2019-03-14 |

## Body

``` python
In [5]: O(A[i])
Out[5]: O(A[i], A, i)

In [8]: O(A[i]).args
Out[8]: (A[i], (A, 0), (i, 0))
```

It should be `O(A[i]).args == (A[i], (A[i], 0))`.

