# 15581: recognize_matrix_expression cannot recognize KroneckerProduct

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15581](https://github.com/sympy/sympy/issues/15581) |
| **State** | open |
| **Labels** | `codegen`, `matrices.expressions` |
| **Opened** | 2018-12-04 |
| **Updated** | 2018-12-04 |

## Body

From https://github.com/sympy/sympy/pull/15562#issuecomment-442641365

```py
>>> i, j = symbols('i j', integer=True)
>>> X = MatrixSymbol('X', 1, n*m)
>>> A1 = MatrixSymbol("A1", n, 1)
>>> A2 = MatrixSymbol("A2", m, 1)
>>> expr = X*KroneckerProduct(A1, A2)
>>> from sympy.codegen.array_utils import *
>>> parse_indexed_expression(expr._entry(i, j))
CodegenArrayContraction(CodegenArrayDiagonal(CodegenArrayTensorProduct(A1, A2, X), (1, 3)), (3,))
>>> recognize_matrix_expression(parse_indexed_expression(expr._entry(i, j)))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/codegen/array_utils.py", line 1020, in recognize_matrix_expression
    rec = _recognize_matrix_expression(expr)
  File "./sympy/codegen/array_utils.py", line 1026, in _recognize_matrix_expression
    args = _recognize_matrix_expression(expr.expr)
  File "./sympy/codegen/array_utils.py", line 1081, in _recognize_matrix_expression
    raise NotImplementedError
NotImplementedError
```

CC @Upabjojr 
