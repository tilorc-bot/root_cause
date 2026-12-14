# 21387: wrong integral calculation for abs() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21387](https://github.com/sympy/sympy/issues/21387) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-04-26 |
| **Updated** | 2021-05-19 |

## Body

I found out that integrate function doesnt work properly for abs() function.
The codes below calculates the same integral via two different methods and the answer is different.

```
integrate(abs(cos(t)) * sin(t), (t, -pi, pi)) # returns 1
r = Piecewise(
    (-cos(t), (t > -pi) & (t < -pi/2)),
    (cos(t) , (t > -pi/2) & (t< pi/2)),
    (-cos(t), (t > pi/2) & (t < pi/1))
)
integrate(r * sin(t), (t, -pi, pi)) # returns 0
```

Since abs(cos(t)) * sin(t) is an odd function the answer should be 0.
