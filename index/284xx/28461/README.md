# 28461: Tensor contraction without differentiating covariant and contravariant indices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28461](https://github.com/sympy/sympy/issues/28461) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-10-09 |
| **Updated** | 2025-11-09 |

## Body

I want to use Butler–Portugal canonicalization to determine whether two given tensor contractions are equivalent, but I don't want to differentiate covariant and contravariant indices. For example I would like to have
```
index_space = TensorIndexType('X')
A = TensorHead('A', [index_space] * 2)
B = TensorHead('B', [index_space] * 1)
A(i, j) * B(j)
```
which gives me error ` ValueError: Repeated index: j` except I change `B(j)` to `B(-j)`

To the best of my (very poor) differential geometry, it's called something like Euclidean metric. I tried all possible options of `metric_symmetry` in `TensorIndexType`, but none of them work.

I guess in principle I could just make all free indices lower, and randomly set half of the dummy indices to upper, but it would be much more convenient to directly do tensor contractions without differentiating upper and lower indices.
