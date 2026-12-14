# 27358: Integrate piecewise 2D function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27358](https://github.com/sympy/sympy/issues/27358) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2024-12-10 |
| **Updated** | 2024-12-11 |

## Body

I try to compute the area of a 2D shape described by a piecewise function f(x,y).
After declaring the piecewise function, I call method `integrate` over a defined range of values for `x` and `y`.
Below is an example where the shape is a circle.

```python
    from sympy import symbols, integrate, Piecewise
    x, y = symbols('x y')
    xc, yc, rc = 5, 5, 1
    circle = (x - xc)**2 + (y - yc)**2 <= rc**2
    circle = Piecewise((1, circle), (0, True))
    integ = integrate(circle, (x, (0, 9)), (y, (0, 9)))
```

I expect the variable `integ` to be a float number (the shape area). But instead it is an instance of `sympy.Integral`.
Calling `evalf()` does not help.

Is it possible to get the result of the evaluated integral ?
