# 18568: Jordan decomposition of scalar multiplied matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18568](https://github.com/sympy/sympy/issues/18568) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-04 |
| **Updated** | 2020-03-06 |

## Body

Jordan decomposition becomes a lot slower for matrix multiplied with symbols
e.g.
```python3
from sympy import *
import cProfile

x = Symbol('x')
A = Matrix([[0, -1, -2, 3], [0, -1, -2, 3], [0, 1, 0, -1], [0, 0, -1, 1]])
cProfile.run('A.jordan_form()')

A = x*A
cProfile.run('A.jordan_form()')
```

However, I've found some useful theory that the new decomposition can be derived from the original `A`
https://math.stackexchange.com/questions/1283446/find-jordan-form-of-%ce%b1a-%ce%b1-is-a-scalar-a-a-matrix
by scaling the eigenvalues `J` and similarity transforming `P`.

For example, there's an obvious relationship between
```python3
A = Matrix([[5, 4, 2, 1], [0, 1, -1, -1], [-1, -1, 3, 0], [1, 1, -1, 2]])
P, J = A.jordan_form()
```
![image](https://user-images.githubusercontent.com/34944973/73769637-5c880d80-47be-11ea-8bcd-ddb4529aeac6.png) ![image](https://user-images.githubusercontent.com/34944973/73769676-6b6ec000-47be-11ea-883f-0eda5028a234.png)

and 
`P, J = (x*A).jordan_form()`
![image](https://user-images.githubusercontent.com/34944973/73769749-8b05e880-47be-11ea-87cb-209941331ebf.png) ![image](https://user-images.githubusercontent.com/34944973/73769765-95c07d80-47be-11ea-954b-54233734f5a3.png)

I think that this can be used to improve `Matrix.exp` and `Matrix.log` or other matrix function computations if it comes up with `f(A*x)` form.
And for more general cases, I'd come up a more general idea of decomposing a common scalar from matrix elements, and computing the matrix decopositions from the simplified matrix, and assembling them, if it can be possible.
