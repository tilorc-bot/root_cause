# 10739: employ transformation simplification for trig expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10739](https://github.com/sympy/sympy/issues/10739) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-03-05 |
| **Updated** | 2019-03-19 |

## Body

It is perhaps worth looking into using transformations to accomplish simplification of trig expressions as they should be much faster:

```
>>> eq
-8*sin(x)*cos(x)/sin(2*x)
>>> eq.simplify()
-4
>>> eq.rewrite(exp).cancel()
-4
```

