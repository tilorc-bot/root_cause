# 10884: Right side matrix brackets print incorrectly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10884](https://github.com/sympy/sympy/issues/10884) |
| **State** | open |
| **Labels** | `matrices`, `printing`, `vector` |
| **Opened** | 2016-03-22 |
| **Updated** | 2017-01-24 |

## Body

```
In [7]: sm.Matrix(frstar)
Out[7]: 
⎡-Ix⋅u₀̇ + Iy⋅u₁⋅u₂ - Iz⋅u₁⋅u₂⎤
⎢                             ⎥
⎢-Ix⋅u₀⋅u₂ - Iy⋅u₁̇ + Iz⋅u₀⋅u₂⎥
⎢                             ⎥
⎢Ix⋅u₀⋅u₁ - Iy⋅u₀⋅u₁ - Iz⋅u₂̇ ⎥
⎢                             ⎥
⎢  -mA⋅(u₁⋅u₅ - u₂⋅u₄ + u₃̇)  ⎥
⎢                             ⎥
⎢ -mA⋅(-u₀⋅u₅ + u₂⋅u₃ + u₄̇)  ⎥
⎢                             ⎥
⎣  -mA⋅(u₀⋅u₄ - u₁⋅u₃ + u₅̇)  ⎦
```

Here is a script to get this result: https://gist.github.com/moorepants/45bec709a2cf27ebf8f9

