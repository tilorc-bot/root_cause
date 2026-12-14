# 14290: simplification of full squares of sums inside sqrt is broken

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14290](https://github.com/sympy/sympy/issues/14290) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-02-20 |
| **Updated** | 2023-12-22 |

## Body

```python
a=Symbol("a", real=True, positive=True)
b=Symbol("b", real=True, positive=True)

first=sympy.sqrt(b**2 + 2*b*a + a**2)
second=sympy.sqrt((b + a)**2)

(first-second).simplify()
```

expected: ```0```
actual: ```- a - b + sqrt(a**2 + 2*a*b + b**2)```

