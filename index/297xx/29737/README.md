# 29737: simplify does not reduce expressions involving LambertW identity W(x)*exp(W(x)) = x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29737](https://github.com/sympy/sympy/issues/29737) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-05-04 |
| **Updated** | 2026-05-05 |

## Body

Expressions involving the defining identity of the Lambert W function are not simplified by `simplify`, even though they are mathematically equivalent. I'm using sympy 1.14.0.

## Steps to Reproduce

```python
from sympy import symbols, exp, LambertW, simplify

a = symbols('a')

expr = exp(LambertW(a)) * LambertW(a) - a
simplify(expr)
```
### Expected behaviour
Should simplify to 
```python
0
```
since by definition: $W(a)e^{W(a)}=a$
### Actual behavior
The expression is returned unchanged:
```python
-a + exp(LambertW(a))*LambertW(a)
```
---
Im aware of #5080 existence, but it's from 2010 and it seems like no one cares anymore.
