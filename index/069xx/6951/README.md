# 6951: Multiple integrals with piecewise should be smarter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6951](https://github.com/sympy/sympy/issues/6951) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `imported`, `integrals` |
| **Opened** | 2013-05-28 |
| **Updated** | 2022-09-21 |

## Body

```
>>> integrate(y*cos(x*y), x, y)
    ⌠
    ⎮ ⎧  x⋅y     for y = 0
    ⎮ ⎨                    dy
    ⎮ ⎩sin(x⋅y)  otherwise
    ⌡

Some issues here:

- The second integral was not computed.
- x*y == sin(x*y) if y = 0.  The division check should check to see if it cancels something out. (this logic could also go in Piecewise, though it might be too smart for it)
- Does it even make sense to have a pointwise condition on the integration variable? If not, is it possible to pass this information through to the subalgorithms?

While we fix this, what is a simple double indefinite integral that doesn't do this (for the tutorial)?
```

Original issue for #6951: http://code.google.com/p/sympy/issues/detail?id=3852
Original author: https://code.google.com/u/asmeurer@gmail.com/

