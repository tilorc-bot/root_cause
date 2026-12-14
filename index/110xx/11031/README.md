# 11031: MutableDenseMatrix determinant calculation failed for complicated matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11031](https://github.com/sympy/sympy/issues/11031) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2016-04-19 |
| **Updated** | 2016-04-20 |

## Body

The following matrix det calculation failed:

`from sympy import Matrix, Symbol, symbols, exp, diff, sqrt, Rational, Idx

C00, C01, C02, C10, C11, C12, C20, C21, C22 = symbols('C00, C01, C02, C10, C11, C12, C20, C21, C22')
F00, F01, F02, F10, F11, F12, F20, F21, F22 = symbols('F00, F01, F02, F10, F11, F12, F20, F21, F22')
Fg11, Fg12, Fg13, Fg21, Fg22, Fg23, Fg31, Fg32, Fg33=symbols(
    'Fg11, Fg12, Fg13, Fg21, Fg22, Fg23, Fg31, Fg32, Fg33')

C=Matrix(3,3, [C00, C01, C02, C10, C11, C12, C20, C21, C22])
F=Matrix(3,3, [F00, F01, F02, F10, F11, F12, F20, F21, F22])
Fg=Matrix(3,3,[Fg11, Fg12, Fg13, Fg21, Fg22, Fg23, Fg31, Fg32, Fg33])

Fg_inv=Fg.inv()

Ce=Fg_inv.T_C_Fg_inv

Cedet=Ce.det()`

