# 19166: one question regarding Jacobian

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19166](https://github.com/sympy/sympy/issues/19166) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-04-22 |
| **Updated** | 2020-06-19 |

## Body

when I do, 
```
x0, y0, x1, y1= sympy.symbols('x0, y0, x1, y1')
f = Matrix([Function('g')(x0, x1), Function('h')(y0, y1)])
k = Matrix([[x0, x1, y0, y1]])
f.jacobian(k)
```
then it give me, this,

![Screenshot (527)](https://user-images.githubusercontent.com/43755000/79988528-b8bf1b80-84e9-11ea-9eaf-5f8341167be1.png)

should the shape of this Jacobian matrix be (2, 4) or (2, 2, 2), that is should it give me a 3 dimensional output, instead of two dimensional?
