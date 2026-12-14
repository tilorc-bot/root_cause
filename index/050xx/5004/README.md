# 5004: Differentiation and Geometric Algebra

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5004](https://github.com/sympy/sympy/issues/5004) |
| **State** | open |
| **Labels** | `Bug`, `imported` |
| **Opened** | 2010-04-20 |
| **Updated** | 2021-11-19 |

## Body

```
Two different ways to do the same thing don't give the same result.

Here is the code sample in order to reproduce the issue. (Full details in attachment)

print '####### RIGHT #######'
theRightDiff=(x*gamma_x).diff(x)
print theRightDiff
print type(theRightDiff)
print gamma_x*theRightDiff
print '####### WRONG #######'
theWrongDiff=diff(x*gamma_x,x)
print theWrongDiff
print type(theWrongDiff)
print gamma_x*theWrongDiff
```

Original issue for #5004: http://code.google.com/p/sympy/issues/detail?id=1905
Original author: https://code.google.com/u/111956095810919425372/

