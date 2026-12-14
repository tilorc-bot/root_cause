# 31236: Arithmetic between explicit matrices and MatrixExpr is not type checker safe / untyped / mistyped

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31236](https://github.com/sympy/sympy/issues/31236) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions`, `typing` |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-22 |

## Body

```
from sympy import Matrix, MatrixSymbol

M = Matrix([[1, 2], [3, 4]])
X = MatrixSymbol("X", 2, 2)

reveal_type(M + X)
reveal_type(X + M)

reveal_type(M - X)
reveal_type(X - M)

reveal_type(M * X)
reveal_type(X * M)

reveal_type(X + X)
reveal_type(X - X)
reveal_type(X * X)
```

`pyright repro.py`

```
repro.py
  repro.py:6:13 - error: Operator "+" not supported for types "MutableDenseMatrix" and "MatrixSymbol" (reportOperatorIssue)
  repro.py:6:13 - information: Type of "M + X" is "Unknown"
  repro.py:7:13 - error: Operator "+" not supported for types "MatrixSymbol" and "MutableDenseMatrix" (reportOperatorIssue)
  repro.py:7:13 - information: Type of "X + M" is "Unknown"
  repro.py:9:13 - error: Operator "-" not supported for types "MutableDenseMatrix" and "MatrixSymbol" (reportOperatorIssue)
  repro.py:9:13 - information: Type of "M - X" is "Unknown"
  repro.py:10:13 - error: Operator "-" not supported for types "MatrixSymbol" and "MutableDenseMatrix" (reportOperatorIssue)
  repro.py:10:13 - information: Type of "X - M" is "Unknown"
  repro.py:12:13 - information: Type of "M * X" is "MutableDenseMatrix"
  repro.py:13:13 - information: Type of "X * M" is "MutableDenseMatrix"
  repro.py:15:13 - information: Type of "X + X" is "MatAdd | Unknown | Expr"
  repro.py:16:13 - information: Type of "X - X" is "MatAdd | Unknown | Expr"
  repro.py:17:13 - information: Type of "X * X" is "Expr | Unknown"
4 errors, 0 warnings, 9 informations
```

`mypy repro.py`

```
repro.py:6: note: Revealed type is "Any"
repro.py:7: note: Revealed type is "Any"
repro.py:9: note: Revealed type is "Any"
repro.py:10: note: Revealed type is "Any"
repro.py:12: note: Revealed type is "sympy.matrices.dense.MutableDenseMatrix"
repro.py:13: note: Revealed type is "Any"
repro.py:15: note: Revealed type is "Any"
repro.py:16: note: Revealed type is "Any"
repro.py:17: note: Revealed type is "Any"
Success: no issues found in 1 source file
```
