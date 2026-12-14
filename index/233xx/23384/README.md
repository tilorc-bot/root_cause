# 23384: Linear Differential Operator Class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23384](https://github.com/sympy/sympy/issues/23384) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-04-18 |
| **Updated** | 2022-05-07 |

## Body

I am developing a linear differential operator class with sdop_test.pdf showing a simple example in Jupyter notebook -
 
[sdop_test.pdf](https://github.com/sympy/sympy/files/8508417/sdop_test.pdf)

The problem I have is when I try to stuff linear differential operator objects into a matrix I get the following errors -
 
[sdop_test_1.pdf](https://github.com/sympy/sympy/files/8508428/sdop_test_1.pdf)

Is there any documentation on how to use custom objects as matrix elements?
Please note that the left and right `*` operations are different.  If `a` is a function and `D` is a differential operator then `a*D` returns a differential operator but `D*a` returns a function.  Also the differential operator class is a ring.
 
