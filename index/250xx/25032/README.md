# 25032: my_matrix.pinv() takes forever, why ? 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25032](https://github.com/sympy/sympy/issues/25032) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2023-04-05 |
| **Updated** | 2023-04-05 |

## Body

I have the very simple following code :
````python
from sympy import symbols
from sympy.matrices import Matrix, diag
p1, p2, p3, p4, p5, p6, p7, p8, p9, p10 = symbols('p1 p2 p3 p4 p5 p6 p7 p8 p9 p10',  integer=True)
prices = diag(p1, p2, p3, p4, p5, p6, p7, p8, p9, p10)
sets = Matrix(        
    [
        [1, 1, 1, 1, 0, 0, 0, 0, 0, 0,],
        [1, 1, 0, 0, 0, 1, 0, 0, 0, 0,],
        [0, 0, 1, 1, 1, 0, 0, 0, 0, 0,],
        [0, 0, 0, 0, 1, 1, 0, 0, 0, 0,],
        [1, 0, 0, 1, 0, 0, 1, 0, 0, 0,],
        [1, 0, 0, 0, 0, 0, 0, 0, 1, 0,],
        [0, 0, 0, 1, 0, 0, 0, 1, 0, 0,],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1,],
    ]
)
my_matrix = sets*prices
````
In Sympy Live Shell (https://live.sympy.org/)
````python
sets.pinv()
````
works perfectly fine, but
````python
(my_matrix*sets).pinv()
````
does not ! Any idea :) ?
