# 13290: solveset returns partial result for periodic Relational 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13290](https://github.com/sympy/sympy/issues/13290) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-09-09 |
| **Updated** | 2019-02-28 |

## Body

```
>>> solveset(cos(x)<S.Half, x, S.Reals)
Interval.open(pi/3, 5*pi/3)
```

This should probably return the union of imageset intervals (if such a thing is possible).

A problem with this result is that representation of Booleans is not correct:

```
>>> (x>0)|Eq(cos(x), 0)
(x > 0) | Eq(cos(x), 0)
>>> _.as_set()
Interval.open(0, oo)
```

This is missing the values for `x = -(2*n + 1)*pi/2` where n is a nonnegative integer.
