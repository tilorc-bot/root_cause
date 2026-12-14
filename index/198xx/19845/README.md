# 19845: Conjugation for noncommutative multiplication is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19845](https://github.com/sympy/sympy/issues/19845) |
| **State** | open |
| **Labels** | `NonCommutative`, `Wrong Result`, `algebras`, `core` |
| **Opened** | 2020-07-26 |
| **Updated** | 2025-01-04 |

## Body

```python3
>>> from sympy import *
>>> x, y = symbols('x y', commutative=False)
>>> conjugate(x * y)
conjugate(x)*conjugate(y)
```

As in the example for quaternion, `conjugate(x * y)` actually equals `conjugate(y)*conjugate(x)` than `conjugate(x)*conjugate(y)`

```python3
>>> from sympy.algebras.quaternion import Quaternion
>>> a = Quaternion(1, 2, 3, 4)
>>> b = Quaternion(5, 6, 7, 8)

>>> conjugate(a * b)
(-60) + (-12)*i + (-30)*j + (-24)*k
>>> conjugate(a) * conjugate(b)
(-60) + (-20)*i + (-14)*j + (-32)*k
>>> conjugate(b) * conjugate(a)
(-60) + (-12)*i + (-30)*j + (-24)*k
```
So now I would raise a question that conjugate should be `conjugate(y)*conjugate(x)`,

But I think that there is no universal property for noncommutative algebra for conjugation because `conjugate(x*y) == conjugate(x)*conjugate(y)` is true for matrix multiplication.
![image](https://user-images.githubusercontent.com/34944973/88477060-d6cc6a00-cf77-11ea-98cd-bee9d56066ff.png)
![image](https://user-images.githubusercontent.com/34944973/88477109-5bb78380-cf78-11ea-8475-cc3362475c89.png)

