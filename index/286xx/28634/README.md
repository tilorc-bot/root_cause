# 28634: convert_array_to_matrix does not recognize diagonal extraction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28634](https://github.com/sympy/sympy/issues/28634) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-11-23 |
| **Updated** | 2025-12-22 |

## Body

This expression

```python
convert_array_to_matrix(ArrayDiagonal(A, (0, 1)))
```

does not recognize a matrix form. I would expect the result to be `DiagonalOf(A)`.
