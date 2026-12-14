# 8408: uncouple broken in sympy 0.7.5

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8408](https://github.com/sympy/sympy/issues/8408) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2014-11-08 |
| **Updated** | 2015-04-18 |

## Body

sympy 0.7.5 :

code :

from sympy import S
from sympy.physics.quantum.spin import JzKet,JzKetCoupled, uncouple
## wrong :

```
print(uncouple(JzKet(0,0),(S(1)/2,S(1)/2)))
sqrt(2)*|1/2,-1/2>x|1/2,1/2>/2 + sqrt(2)*|1/2,1/2>x|1/2,-1/2>/2
```
## right :

```
print(uncouple(JzKetCoupled(0,0,(S(1)/2,S(1)/2))))
-sqrt(2)*|1/2,-1/2>x|1/2,1/2>/2 + sqrt(2)*|1/2,1/2>x|1/2,-1/2>/2
```

