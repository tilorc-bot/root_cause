# 6427: Integrating simple DiracDelta

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6427](https://github.com/sympy/sympy/issues/6427) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-07-20 |
| **Updated** | 2021-11-19 |

## Body

```
I want to compute the following integral

∞ 1 1                                
⌠ ⌠ ⌠                                
⎮ ⎮ ⎮ DiracDelta(-z + x - y) dy dx dz
⌡ ⌡ ⌡                                
0 0 0                                

integrate(integrate(integrate(DiracDelta(-z + x - y), (y, 0, 1)), (x, 0 ,1)), (z, 0, oo))

which becomes 
integrate(integrate(
    -Heaviside(x - z) + Heaviside(x - z - 1)
    , (x, 0 ,1)), (z, 0, oo))

the next integral involves lots of G functions. The final integral fails.
```

Original issue for #6427: http://code.google.com/p/sympy/issues/detail?id=3328
Original author: https://code.google.com/u/109882876523836932473/
Original owner: https://code.google.com/u/102137482174297837682/

