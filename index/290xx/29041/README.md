# 29041: _matrix_pow_by_jordan_blocks()  is extremely slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29041](https://github.com/sympy/sympy/issues/29041) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2026-01-28 |
| **Updated** | 2026-04-08 |

## Body

This test case was removed in gh-28195, Since now jordan form(matrix with rational coefficient)  allow eigenvalue with rootof form.

```
    m = Matrix([[3, 0, 0, 0, -3], [0, -3, -3, 0, 3], [0, 3, 0, 3, 0], [0, 0, 3, 0, 3], [3, 0, 0, 3, 0]])
    raises(MatrixError, lambda: m._matrix_pow_by_jordan_blocks(S(10)))
```

now when we test it we can see this is extremely slow.

https://github.com/sympy/sympy/blob/841185289d56b5cbdb7fb5b9718c8c97b6339982/sympy/matrices/matrixbase.py#L4078

This line make it slower ie p.inv().

see

```
%time m2 = p.to_DM().to_field().inv().to_Matrix()
CPU times: total: 11.9 s
Wall time: 22.8 s
```

```
%time m3 = p.inv(method = "LU")
CPU times: total: 984 ms
Wall time: 1.52 s
```
