# 10851: integrate(risch=True) splits integral but doesn't compute it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10851](https://github.com/sympy/sympy/issues/10851) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2016-03-17 |
| **Updated** | 2019-03-20 |

## Body

From https://github.com/sympy/sympy/issues/10798

```
In [1]: integrate(integrate(1/(1-(x*y)**2), (x, 0, 1)), y, risch=True)
Out[1]:
⌠               ⌠               ⌠                   ⌠
⎮    ⎛-1 ⎞      ⎮     ⎛1⎞       ⎮     ⎛    1⎞       ⎮    ⎛    1⎞
⎮ log⎜───⎟      ⎮ -log⎜─⎟       ⎮ -log⎜1 - ─⎟       ⎮ log⎜1 + ─⎟
⎮    ⎝ y ⎠      ⎮     ⎝y⎠       ⎮     ⎝    y⎠       ⎮    ⎝    y⎠
⎮ ──────── dy + ⎮ ──────── dy + ⎮ ──────────── dy + ⎮ ────────── dy
⎮    y          ⎮    y          ⎮      y            ⎮     y
⌡               ⌡               ⌡                   ⌡
───────────────────────────────────────────────────────────────────
                                 2

In [2]: integrate(integrate(1/(1-(x*y)**2), (x, 0, 1)), y, risch=True).doit()
Out[2]:
                               ⎛    ⅈ⋅π⎞          ⎛    2⋅ⅈ⋅π⎞
     2⎛-1 ⎞      2⎛1⎞          ⎜   ℯ   ⎟          ⎜   ℯ     ⎟
  log ⎜───⎟   log ⎜─⎟   polylog⎜2, ────⎟   polylog⎜2, ──────⎟
      ⎝ y ⎠       ⎝y⎠          ⎝    y  ⎠          ⎝     y   ⎠
- ───────── + ─────── + ──────────────── - ──────────────────
      4          4             2                   2

```

The integrals that are polylogs aren't elementary, so risch can't do them, but the other two are. How do they end up getting split up, but not computed? 

