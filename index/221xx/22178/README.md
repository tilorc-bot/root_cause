# 22178: Improvements in Sum.doit() for functions having the +/- operator .

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22178](https://github.com/sympy/sympy/issues/22178) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2021-09-29 |
| **Updated** | 2021-10-01 |

## Body

While trying to approach another issue(#14410) , I realized that Sum.doit() doesn't work as expected and certainly needs improvements to solve a couple of issues I browsed through .

1) `Sum.doit()` for functions having the  +/-  operator doesn't always give expected outputs, for eg
```
>>> Sum((3+x) , (x,1,oo)).doit()
oo
>>> Sum((3-x) , (x,1,oo)).doit()
Sum(3 - x, (x, 1, oo))
>>> Sum((3-x) , (x,4,oo)).doit()
-oo
```
At first look this indicates  that maybe `doit`  is checking for the first term whether +ve/-ve and then returns `oo/-oo` accordingly .But the next example shows that might not be the case 

```
>>> Sum( x**2 - x**3, (x,1,oo)).doit()
-oo
>>> Sum( x**2 - x**3, (x,0,oo)).doit()
Sum(-x**3 + x**2, (x, 0, oo))
>>> Sum( x**2 - x**3, (x,-1,oo)).doit()
Sum(-x**3 + x**2, (x, -1, oo))
```

This example shows that if there's a possibility to get both +ve and -ve terms from the Sum ,then `Sum.doit()` doesn't perform as expected and the first intuition is probably not correct .

2) An alternating series passed inside Sum either with or without  the +/- operators  eg `Sum(((-1)**x *(x**2 + 1)/x) , (x,1,oo))`  or  `Sum((3 + (-1)**x *(x**2 + 1)/x) , (x,1,oo))`  which would eventually diverge should be returning `None `cause this would oscillating between +oo and -oo eventually . As of now this is yet to be implemented
```
>>> Sum(((-1)**x *(x**2 + 1)/x) , (x,1,oo)).doit()
Sum((-1)**x*(x**2 + 1)/x, (x, 1, oo))
>>> Sum((3 + (-1)**x *(x**2 + 1)/x) , (x,1,oo)).doit()
Sum((-1)**x*(x**2 + 1)/x + 3, (x, 1, oo))
``` 
