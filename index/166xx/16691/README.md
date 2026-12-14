# 16691: simplify(A*(B*A)**-1*B) doesn't simplify for noncommutative A and B

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16691](https://github.com/sympy/sympy/issues/16691) |
| **State** | open |
| **Labels** | `NonCommutative`, `simplify` |
| **Opened** | 2019-04-19 |
| **Updated** | 2019-04-27 |

## Body

```py
>>> A, B = symbols("A B", commutative=False)
>>> simplify(A*(B*A)**-1*B)
       -1
A⋅(B⋅A)  ⋅B
>>> expand(A*(B*A)**-1*B)
1
```
@smichr adds
Here is another situation where simplification does not occur:
```
>>> eq = A*(A*B)**2
>>> nc_simplify(eq.expand())
A**2*B*A*B
```
