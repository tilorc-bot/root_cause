# 26835: Failure to simplify 2*sin(a/2)*cos(a/2) when other factors are involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26835](https://github.com/sympy/sympy/issues/26835) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-07-19 |
| **Updated** | 2024-07-19 |

## Body

`2*sin(a/2)*cos(a/2)` on its own gets simplified to `sin(a)` as it should. But multiplying this expression by other unrelated factors breaks this simplification. 

```python
from sympy import symbols, sin, cos, simplify

a, b, c = symbols("a b c", real=True)

print(simplify(2*sin(a/2)*cos(a/2))) # sin(a) -> good

print(simplify(2*sin(a/2)*cos(a/2)*c*b)) # b*c*sin(a) -> good

print(simplify(2*sin(a/2)*cos(a/2)*cos(c)*cos(b))) # 2*sin(a/2)*cos(a/2)*cos(b)*cos(c)
                                                   # but should be simplified to
                                                   # sin(a)*cos(b)*cos(c)
```
