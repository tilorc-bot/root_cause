# 19340: Correctly handle boolean expression composed of Or, And, etc.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19340](https://github.com/sympy/sympy/issues/19340) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-17 |
| **Updated** | 2020-05-17 |

## Body

@czgdp1807 
The following code will trigger the problem:
```
import sympy as sp
x,y = sp.symbols('x y')
piecewise = sp.Piecewise((1, sp.And(x < 1, y < 1)), (0, True))
piecewise_nfloat = sp.nfloat(piecewise)
print(piecewise)
print(piecewise_nfloat)
```

_Originally posted by @molysgaard in https://github.com/sympy/sympy/pull/17790#issuecomment-546692345_
