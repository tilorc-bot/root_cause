# 11082: Matrix determinant calculation is too aggressive with simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11082](https://github.com/sympy/sympy/issues/11082) |
| **State** | open |
| **Labels** | `matrices`, `simplify` |
| **Opened** | 2016-05-06 |
| **Updated** | 2023-07-06 |

## Body

You can see [here](https://github.com/sympy/sympy/blob/ef47677483b2f29d0b8e6a0eb45de72b2e34477d/sympy/matrices/matrices.py#L2612) that the bareis determinant method calls `cancel` in order to cancel out fractions. But if the matrix in question has large expressions, this does too much, and can slow things down. 

See for instance https://stackoverflow.com/questions/37026935/speeding-up-computation-of-symbolic-determinant-in-sympy, where it was faster to compute the general formula for the determinant and substitute values in than to compute `M.det()` directly. 

