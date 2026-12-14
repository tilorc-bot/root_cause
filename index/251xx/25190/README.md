# 25190: Logscale plotting uses incorrect x range for `adaptive=False`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25190](https://github.com/sympy/sympy/issues/25190) |
| **State** | open |
| **Labels** | `Add test to close`, `already solved in master`, `plotting` |
| **Opened** | 2023-05-30 |
| **Updated** | 2025-02-10 |

## Body

```
from sympy import cos, log, plot
from sympy.abc import x

plot(sin(log(x)), (x, .001, 10), xscale='log')
```
![image](https://github.com/sympy/sympy/assets/34944973/7584d611-b9c0-4b25-975f-4f3b4e6225c9)

```
plot(sin(log(x)), (x, .001, 10), xscale='log', adaptive=False)
```
![image](https://github.com/sympy/sympy/assets/34944973/7c5f1608-507c-4234-80e5-dad74cc56baf)

