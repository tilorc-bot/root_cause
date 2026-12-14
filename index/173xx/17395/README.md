# 17395: Unevaluated expressions are not numerically stable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17395](https://github.com/sympy/sympy/issues/17395) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-08-12 |
| **Updated** | 2026-11-14 |

## Body

```
>>> a = floor(csch(atanh(pi), evaluate=False), evaluate=False)
>>> b = a.doit()
>>> N(a)
-1.00000000000000
>>> N(b)
0
>>> a
floor(csch(atanh(pi)))
>>> b
floor(sqrt(1 - pi**2)/pi)
```

Or

```
>>> a = Ei(sinc(pi, evaluate=False), evaluate=False)
>>> b = a.doit()
>>> N(a)
-47.5244352053707
>>> N(b)
-oo
>>> a
Ei(sinc(pi))
>>> b
-oo
```
