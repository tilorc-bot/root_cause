# 8981: Tensor module - there can be no symmetry between different index types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8981](https://github.com/sympy/sympy/issues/8981) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2015-02-12 |
| **Updated** | 2019-03-22 |

## Body

```
A = tensorhead('A', [L, S], [[1, 1]])
```

This creates `A` as a symmetric tensor, but `L` and `S` are different index types: they cannot be interchanged.

