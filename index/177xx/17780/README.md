# 17780: trigsimp takes forever on trig expressions with high degree polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17780](https://github.com/sympy/sympy/issues/17780) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-10-23 |
| **Updated** | 2019-10-23 |

## Body

```
>>> from sympy import trigsimp, fu, symbols, sin
>>> x = symbols('x')
>>> trigsimp(sin((x+1)**9))
```
never finishes whereas
```
>>> fu(sin((x+1)**9))
sin((x+1)**9)
```
evaluates instantly.  Is trigsimp is getting stuck trying to apply the trig sum formula?
