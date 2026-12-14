# 12532: Cannot substitute upper limit of Sum created with Idx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12532](https://github.com/sympy/sympy/issues/12532) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2017-04-11 |
| **Updated** | 2017-04-15 |

## Body

Reported at https://stackoverflow.com/questions/43355448/substituting-symbols-in-summation-expression-in-sympy

```py
>>> i = Idx('i', (1, n))
>>> d = IndexedBase('d')
>>> s = Sum(d[i], i)
>>> s.subs(n, 5)
Sum(d[i], (i, 1, 5))
>>> s.subs(n, 5).doit()
5*d[i]
```

It works if you do the limits normally:

```
>>> i = Idx('i')
>>> s = Sum(d[i], (i, 1, n))
>>> s.subs(n, 5)
Sum(d[i], (i, 1, 5))
>>> s.subs(n, 5).doit()
d[1] + d[2] + d[3] + d[4] + d[5]
```
