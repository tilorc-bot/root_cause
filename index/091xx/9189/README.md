# 9189: Integrate over Union of Interval's raises Exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9189](https://github.com/sympy/sympy/issues/9189) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals`, `stats` |
| **Opened** | 2015-03-23 |
| **Updated** | 2020-05-29 |

## Body

```
var('x')
integrate(1, (x, Interval(3, 5)))
```

this one works.

```
integrate(1, (x, Union(Interval(1, 2), Interval(3, 5))))
```

this one does not work.

