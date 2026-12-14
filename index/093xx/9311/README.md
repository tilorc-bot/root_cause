# 9311: Substitute: Matrix generated using MatrixSymbol behaves different as one generated with Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9311](https://github.com/sympy/sympy/issues/9311) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2015-04-16 |
| **Updated** | 2019-03-22 |

## Body

This code works:

```
[x1,x2,x3,x4]=sympy.symbols(['x1','x2','x3','x4'])
A=sympy.Matrix([[x1,x2],[x3,x4]])
An=A.subs({x1:1,x2:1,x3:1,x4:1})
```

This code doesn`t work:

```
X = sympy.MatrixSymbol('x',2,2)
subs_dict = {x:np.matrix(np.random.rand(2,2))}
A=sympy.Matrix(X)
A.subs(subs_dict)
```

In my opinion it should be a feature of sympy.

