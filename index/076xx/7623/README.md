# 7623: Fix series printer for series not centered at 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7623](https://github.com/sympy/sympy/issues/7623) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2014-06-21 |
| **Updated** | 2015-05-01 |

## Body

```
In [1]: tan(x).series(x, pi/2)
Out[1]:
                     3            5
              ⎛    π⎞      ⎛    π⎞
              ⎜x - ─⎟    2⋅⎜x - ─⎟         ⎛       6       ⎞
    1     π   ⎝    2⎠      ⎝    2⎠    x    ⎜⎛    π⎞       π⎟
- ───── - ─ + ──────── + ────────── + ─ + O⎜⎜x - ─⎟ ; x → ─⎟
      π   6      45         945       3    ⎝⎝    2⎠       2⎠
  x - ─
      2

```

The x/3 term should go before the -pi/6 term. 

