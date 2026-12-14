# 10510: N-dim array with rank zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10510](https://github.com/sympy/sympy/issues/10510) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-02-02 |
| **Updated** | 2019-03-20 |

## Body

A rank zero tensor should be a scalar.

Should N-dim arrays in _sympy.tensor.array_ return the scalar if created with _shape = ()_ ?

There is a bug in the array printer. Rank zero arrays are not correctly displayed.

