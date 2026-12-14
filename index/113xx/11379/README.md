# 11379: list(Intersection) gives unexpected result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11379](https://github.com/sympy/sympy/issues/11379) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2016-07-11 |
| **Updated** | 2016-07-11 |

## Body

```
In [41]: solveset(S(4)/3*radius**3 - volume, radius, domain=S.Reals)
Out[41]:
          ⎧                 ⎛⎧    2/3      3⋅volume    ⎞⎫
          ⎪3 ___ 3 ________ ⎜⎪(-1)     for ──────── < 0⎟⎪
(-∞, ∞) ∩ ⎨╲╱ 6 ⋅╲╱ volume ⋅⎜⎨                4        ⎟⎬
          ⎪                 ⎜⎪                         ⎟⎪
          ⎩                 ⎝⎩   1        otherwise    ⎠⎭

In [42]: list(solveset(S(4)/3*radius**3 - volume, radius, domain=S.Reals))
Out[42]:
⎡                 ⎛⎧    2/3      3⋅volume    ⎞                         ⎛⎧    2/3      3⋅volume    ⎞    ⎤
⎢3 ___ 3 ________ ⎜⎪(-1)     for ──────── < 0⎟        3 ___ 3 ________ ⎜⎪(-1)     for ──────── < 0⎟    ⎥
⎢╲╱ 6 ⋅╲╱ volume ⋅⎜⎨                4        ⎟ > -∞ ∧ ╲╱ 6 ⋅╲╱ volume ⋅⎜⎨                4        ⎟ < ∞⎥
⎢                 ⎜⎪                         ⎟                         ⎜⎪                         ⎟    ⎥
⎣                 ⎝⎩   1        otherwise    ⎠                         ⎝⎩   1        otherwise    ⎠    ⎦
```

`volume` should be set with `real=True`.

The list entry appears to be a boolean, but it should be an Expr. Perhaps it should just give the answer in the finite set. Or else use a Piecewise somehow. 

