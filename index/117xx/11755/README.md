# 11755: Limit in Multivar don't is calculated correctly - limit(x*y, x, oo)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11755](https://github.com/sympy/sympy/issues/11755) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2016-10-23 |
| **Updated** | 2022-03-09 |

## Body

Hi, well actually the limit function works nice with 1 var function, but with multivar is returning other thing, first an example, and technically this issue is valid to any func woth more than 2 vars, (>=2):

```
>>> x, y=symbols("x y")
>>> limit(x*y, x, oo)
oo*sign(y)
```

So, if you don't know what represent `y` you can't know the limit, because you don't know the relation or tendency, an example, what happen if y is 0?, the limit is 0 then the result is incorrect, i recommend in this cases return the same expression like an integral it can't be calculated, and wait to get a correct expression to be calculated with a `.doit()` like:

```
>>> a = limit(x*y, x, oo)
limit(x*y, x, oo)
>>> limit(a, y, 0)
limit(limit(x*y, x, oo), y, 0)
>>> a.subs({y: 0})
0
>>> limit(a, y, 3)
oo
>>> b = a.subs({y: 1/x^2})
limit(x/x^2, x, oo)
>>> b.doit()
0
>>> a.subs({y: 2/x}).doit()
2
```

Thx. Cya.

