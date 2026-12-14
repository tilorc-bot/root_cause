# 20535: Error thrown by `integrate`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20535](https://github.com/sympy/sympy/issues/20535) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-12-03 |
| **Updated** | 2020-12-03 |

## Body

```python
from sympy import *
_z = Dummy('z')
a = symbols('a', positive=True)
x = Integral(exp(-_z), (_z, Intersection(Interval(0, oo), Interval(a, oo))))
print(x.doit())
```

_Originally posted by @Maelstrom6 in https://github.com/sympy/sympy/issues/20529#issuecomment-737711255_
