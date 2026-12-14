# 4367: allow lambdify to take vectors and matrices are arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4367](https://github.com/sympy/sympy/issues/4367) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported`, `matrices` |
| **Opened** | 2009-01-19 |
| **Updated** | 2021-11-19 |

## Body

bc.. It would be nice to have the following code work. With the attached patch,
it does. (Sorry I can't post to sympy-patches for some reason -- I have now
subscribed and my post is still not getting through.)

```
X=sympy.DeferredVector('X')
M=Matrix([[X[0]**2, X[0]*X[1], X[0]*X[2]],
          [X[1]*X[0], X[1]**2, X[1]*X[2]],
          [X[2]*X[0], X[2]*X[1], X[2]**2]])
f = lambdify(X, M, "numpy")

Xh = array([1.0, 2.0, 3.0])
expected = matrix([[Xh[0]**2, Xh[0]*Xh[1], Xh[0]*Xh[2]],
                   [Xh[1]*Xh[0], Xh[1]**2, Xh[1]*Xh[2]],
                   [Xh[2]*Xh[0], Xh[2]*Xh[1], Xh[2]**2]])
actual = f(Xh)
assert numpy.allclose(actual,expected)
```

p. Original issue for "#4367":https://github.com/sympy/sympy/issues/4367: "http://code.google.com/p/sympy/issues/detail?id=1268":http://code.google.com/p/sympy/issues/detail?id=1268

p. Original author: "https://code.google.com/u/114206442076551750786/":https://code.google.com/u/114206442076551750786/

