# 24004: Incorrect definite integral with atan2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24004](https://github.com/sympy/sympy/issues/24004) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2022-09-02 |
| **Updated** | 2022-09-02 |

## Body

This integral evaluates to 0 when it should be `2*pi`:
```python
In [16]: i = Integral(sin(x)*atan2(sin(x), cos(x)), (x, -pi, pi))

In [17]: i
Out[17]: 
π                                 
⌠                                 
⎮  sin(x)⋅atan2(sin(x), cos(x)) dx
⌡                                 
-π                                

In [18]: i.evalf()
Out[18]: 6.28318530717959

In [19]: i.doit()
Out[19]: 0
```
I think the problem is that it has a discontinuous antiderivative:
```python
In [20]: integrate(sin(x)*atan2(sin(x), cos(x)), x)
Out[20]: sin(x) - cos(x)⋅atan2(sin(x), cos(x))
```
This is is discontinuous at `-pi` and `pi`. If the lower limit is taken slightly above `-pi` then the correct answer is given:
```python
In [25]: integrate(sin(x)*atan2(sin(x), cos(x)), (x, -pi+1e-10, pi))
Out[25]: 2.0⋅π
```
