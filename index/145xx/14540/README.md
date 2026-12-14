# 14540: Substituting MatrixSymbol in Matrix only changes first component

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14540](https://github.com/sympy/sympy/issues/14540) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-03-20 |
| **Updated** | 2019-02-26 |

## Body

When substituting a `MatrixSymbol` in a `Matrix`, only the first `Matrix` component is changed.

MVCE:
```python
import sympy

a = sympy.MatrixSymbol('a', 2, 1)

A = sympy.Matrix([[a[0], a[1]**2]])                                             

a_vals = [1.0, 2.0]
print(A.subs(zip(a, a_vals)))
```

Output:
```
Matrix([[1.00000000000000, a[1, 0]**2]])
```

Expected output:
```
Matrix([[1.00000000000000, 4.00000000000000]])
```
