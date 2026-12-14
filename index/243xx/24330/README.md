# 24330: copy torch tensor to sympy matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24330](https://github.com/sympy/sympy/issues/24330) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-11-30 |
| **Updated** | 2022-12-21 |

## Body

I have a torch tensor
```
torch_tensor = torch.randn(2, 2)
```

I create a sympy matrix
```
sympy_matrix = Matrix(MatrixSymbol('M', 2, 2))
```
how do I copy the torch tensor values to sympy matrix?
```
sympy_matrix.subs(sympy_matrix, torch_tensor) # does not work
```
(would also like to copy pandas data frame to sympy matrix)
