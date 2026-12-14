# 15822: Sympy still gives the equation of evolute of the ellipse when the ellipse is degenerate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15822](https://github.com/sympy/sympy/issues/15822) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2019-01-21 |
| **Updated** | 2020-10-29 |

## Body

![image](https://user-images.githubusercontent.com/42106787/51499882-f1a5a780-1df1-11e9-94b3-a2bb1a6709c7.png)
Above is the standard equation of an ellipse with `Center(x1,y1)` since the eccentricity of an ellipse is in `[0,1)` but if any of `a` and `b` is equal to `0` ellipse is not defined and we cannot make an ellipse.
So my issues are:

#### (1) Why in PR #7614 which is to find evolute of the ellipse gives the equation of evolute if either of `a` and `b` is `0` means the evolute of ellipse returns an imaginary equation.

```
>>> from sympy import *
>>> e1 = Ellipse(Point2D(0, 0), 1, 0)
>>> e1.evolute()
x**(2/3) - 1
```

above code has `a = 0`

```
>>> from sympy import *
>>> e2 = Ellipse(Point2D(0, 0), 0, 1)
>>> e2.evolute()
y**(2/3) - (-1)**(2/3)
```

above code has `b = 0`

#### (2) I also want to know that if both `a` and `b` are equal, not equal to `0` means circle why it raises `NotImplementedError` means it can return an imaginary equation of evolute of the circle because the circle is also the type of ellipse.

```
>>> from sympy import *
>>> c1 = Circle(Point2D(0, 0), 1)
>>> c1.evolute()
NotImplementedError
```

