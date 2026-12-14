# 11279: solve() doesn't provide a value for all the variables requested

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11279](https://github.com/sympy/sympy/issues/11279) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-06-23 |
| **Updated** | 2019-03-15 |

## Body

```
X, RADIUS, RADIANS  = symbols('x radius radians')
solve([Eq(X, RADIUS * cos(RADIANS)), Eq(RADIANS, 0)], [X, RADIUS, RADIANS])
```

The result of solve is:

```
[{radians: 0, radius: x}]
```

I asked for X, RADIUS, and RADIANS... but there is no X in the result.  Of course, I can see that radius = x, so x = radius, but I feel that the result should be:

```
[{radians: 0, radius: x, x: radius}]
```

asmeurer from the gitter chat suggested I report this as a bug.

