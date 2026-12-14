# 23998: Inconsistent Fortran printing for Indexed, ArraySymbol and MatrixSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23998](https://github.com/sympy/sympy/issues/23998) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2022-08-31 |
| **Updated** | 2022-09-22 |

## Body

```python
from sympy import MatrixSymbol, IndexedBase
from sympy.tensor.array.expressions import ArraySymbol
print(fcode(IndexedBase('I', (5,5))[0,0]))
print(fcode(ArraySymbol('A', (5,5))[0,0]))
print(fcode(MatrixSymbol('M', 5, 5)[0,0]))
```
```
      I(0, 0)
      A[0, 0]
      M(1, 1)
```
`ArraySymbol` is just wrong using the bracket notation. I think `Indexed` should print as `I(1,1)` like `MatrixSymbol` does, considering that would be the standard in Fortran. Changing it would potentially break currently working code. (If anyone is using it).
