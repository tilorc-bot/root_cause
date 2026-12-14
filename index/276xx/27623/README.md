# 27623: `x + sqrt(y)` cannot be simplified correctly in relational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27623](https://github.com/sympy/sympy/issues/27623) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-20 |
| **Updated** | 2025-02-22 |

## Body

```python
from sympy import *

x = Symbol("x")
y = Symbol("y")

(x + sqrt(y) >= x - sqrt(y)).simplify()
```

should simplify to `sqrt(y) >= 0` but it does not.

Note that it does simplify to that without the sqrt even when `y` is complex.

```python
from sympy import *

x = Symbol("x")
y = Symbol("y")

(x + y >= x - y).simplify()
```
-->

`y >= 0`
