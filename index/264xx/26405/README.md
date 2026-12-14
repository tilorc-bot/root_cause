# 26405: x.subs(1/x,y) behavior differs when x is symbol and when x is a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26405](https://github.com/sympy/sympy/issues/26405) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-03-25 |
| **Updated** | 2024-04-01 |

## Body

```
>>> x.subs(1/x, y)
1/y
>>> cos(x).subs(1/cos(x), y)
cos(x)               <- should be 1/y?

for i in (var('x'), f(x), cos(x)):
    print (i,Tuple(i**2,i,1/i,1/i**2).subs(i,y))
    print (i,Tuple(i**2,i,1/i,1/i**2).subs(1/i,1/y))

x (y**2, y, 1/y, y**(-2))
x (y**2, y, 1/y, y**(-2))  <--1/x targets x**2 and x
f(x) (y**2, y, 1/y, y**(-2))
f(x) (y**2, f(x), 1/y, y**(-2))  <-- 1/f(x) targets f(x)**2 but not f(x)
cos(x) (y**2, y, 1/y, y**(-2))
cos(x) (y**2, cos(x), 1/y, y**(-2))  <-- 1/cos(x) targets cos(x)**2 but not f(x)
```

