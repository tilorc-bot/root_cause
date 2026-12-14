# 7867: evalf of expression that is 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7867](https://github.com/sympy/sympy/issues/7867) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2014-08-14 |
| **Updated** | 2014-11-26 |

## Body

When evalf tries to evaluate an expression that is zero, it will return an evaluated value with precision of 1 (meaning it didn't evaluate with precision). There are two cases that might be encountered: one with subs and one without.

with:

```
>>> (x-1).evalf(subs={x:1})
0.e-125
>>> _._prec
1
```

without:

```
>>> (cos(1)**2+sin(1)**2-1).n()
-0.e-124
>>> _._prec
1
```

When there are subs and a 0 is obtained, it seems like it might be worth simply trying the subs and if it's 0 then a 0 could be returned rather than the precision-less zero. In the other case, perhaps it is best to leave the result as precisionless since without simplification it may be impossible to distinguish between an actual zero and a number that is some finite amount different than zero.

