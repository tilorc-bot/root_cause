# 27082: simplify roots with base having surds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27082](https://github.com/sympy/sympy/issues/27082) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-09-18 |
| **Updated** | 2024-09-18 |

## Body

Should we have a method of simplification like `sqrtdenest` that will recognize when it is possible to denest a different root of a number? For example, the following could be `1 + 2*sqrt(7)`
```python
>>> simplify(root(((1+2*sqrt(7))**3).expand(), 3))
(85 + 62*sqrt(7))**(1/3)
```
Recognizing that the denesting is possible could be done by looking for a rational solution in the following
```python
>>> eq = expand((x + y*sqrt(7))**3)
>>> a = eq.subs(sqrt(7), 0)
>>> b = eq - a
>>> g = groebner([a-85, b-62*sqrt(7)],(x,y))
>>> real_roots(g[1])
[2]
>>> solve(g[0].subs(y, _[0]))
[1]
```
