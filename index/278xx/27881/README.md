# 27881: x - x wrongly simplifies to 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27881](https://github.com/sympy/sympy/issues/27881) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions`, `core` |
| **Opened** | 2025-04-03 |
| **Updated** | 2025-04-07 |

## Body

```python
from sympy import symbols, oo
x =  symbols("x", infinite=True)
print(x - x) # 0
print(oo - oo) # nan
```

x - x should only simplify to 0 if x is assumed finite.

Related: https://github.com/sympy/sympy/issues/25344, https://github.com/sympy/sympy/issues/25263


Edit: Here's an example of something similar happening:

```python
from sympy import symbols, simplify, oo

x, y = symbols('x y')
expr = abs(x) * abs(y) - abs(x * y)

print(simplify(expr)) # 0
print(simplify(expr.subs(x, oo))) # nan
```
