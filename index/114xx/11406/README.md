# 11406: Order not parsing Indexed correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11406](https://github.com/sympy/sympy/issues/11406) |
| **State** | open |
| **Labels** | `series`, `tensor` |
| **Opened** | 2016-07-17 |
| **Updated** | 2019-03-14 |

## Body

``` python
In [3]: A = IndexedBase("A")

In [4]: Order(A[i])
Out[4]: O(A[i], A, i)

In [5]: Order(A[i], A[i])
Out[5]: O(A[i])

In [6]: Order(A[i]**2)
Out[6]: O(A[i]**2, A, i)

In [7]: Order(A[i]**2, A[i])
Out[7]: O(A[i]**2)
```

4 should be equal to 5
6 should be equal to 7

The problem: Order's class constructor reads all `free_symbol` s in the expression, where both _A_ and _i_ are located.

**WARNING**: if you change `free_symbol` 's behavior, a lot of clutter may appear in the code printers.

