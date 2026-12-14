# 15461: PermuteDims in sympy.codegen.array_utils wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15461](https://github.com/sympy/sympy/issues/15461) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-11-06 |
| **Updated** | 2019-03-20 |

## Body

The class `CodegenArrayPermuteDims` is probably permuting the array axes in the inverse order:

```python
In [10]: CodegenArrayTensorProduct(M, N).shape
Out[10]: (1, 2, 3, 4)

In [4]: cg = CodegenArrayPermuteDims(CodegenArrayTensorProduct(M, N), [1, 2, 3, 0])

In [5]: cg.shape
Out[5]: (4, 1, 2, 3)

In [7]: permutedims(Array.zeros(1,2,3,4), [1, 2, 3, 0]).shape
Out[7]: (2, 3, 4, 1)

In [9]: np.transpose(np.zeros((1,2,3,4)), [1, 2, 3, 0]).shape
Out[9]: (2, 3, 4, 1)
```

The axes are permuted with the inverse permutation.

Check:
- permutation of `.shape`
- code parsing for matrix expressions.
