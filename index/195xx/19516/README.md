# 19516: type(Poly / int) = add.Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19516](https://github.com/sympy/sympy/issues/19516) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-08 |
| **Updated** | 2025-02-25 |

## Body

It does seem to work with all other arithmetic operations:
```python
import sympy

x = sympy.symbols("x")

p = sympy.poly(x ** 3 + x)

print(type(p))
print(type(p + 1))
print(type(p - 1))
print(type(p * 1))
print(type(p / 1))  # !
```
```
<class 'sympy.polys.polytools.Poly'>
<class 'sympy.polys.polytools.Poly'>
<class 'sympy.polys.polytools.Poly'>
<class 'sympy.polys.polytools.Poly'>
<class 'sympy.core.add.Add'>
```
