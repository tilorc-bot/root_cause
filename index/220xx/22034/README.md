# 22034: Bug in sum between BlockMatrix and Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22034](https://github.com/sympy/sympy/issues/22034) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2021-09-06 |
| **Updated** | 2021-09-10 |

## Body

The following simple operations provide unexpected results. Let us define
```python
import sympy as sym
n = 10
I = sym.Identity(n)
O = sym.ZeroMatrix(n, n)
I2_block = sym.BlockMatrix([[I, O], [O, I]])
I2 = sym.Identity(2*n)
```

Then, the line
```python
print(sym.block_collapse(I2_block - I2))
```
produces the following (clearly incorrect) result
```
Matrix([
[2*I,   0],
[  0, 2*I]]) - I
```

On the other hand, the line
```python
print(sym.block_collapse(I2_block + I2))
```
never terminates. In particular, in enters in an infinite loop at
https://github.com/sympy/sympy/blob/6ef14a954288079cde3d1bf304189f6b8f9296dc/sympy/strategies/core.py#L9
