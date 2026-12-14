# 19121: plot3d(atan2(y,x),(x,-7,7),(y,-7,7)) return wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19121](https://github.com/sympy/sympy/issues/19121) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-04-14 |
| **Updated** | 2020-04-16 |

## Body

```python
from sympy import *
from sympy.plotting import *
plot3d(atan2(y,x),(x,-7,7),(y,-7,7))
```

![image](https://user-images.githubusercontent.com/30024051/79187592-3c9f4680-7e0c-11ea-8bba-1688addc2de7.png)

