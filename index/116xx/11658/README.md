# 11658: Solve: when we request symbols or none symbols in a system with inf sols only some are passed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11658](https://github.com/sympy/sympy/issues/11658) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, well when we request symbols but the system have multiples solutions we only get one of it, the focus here its the solutions are incomplete:

```
>>> solve([Eq(20*x,20*y)], x, y)
{x: y}
```

this should be:

```
>>> solve([Eq(20*x,20*y)], x, y)
{x: y, y: y}
```

equal to:

```
>>> solve([Eq(20*x,20*y)])
{x: y, y: y}
```

This is very important to don't confuse with https://github.com/sympy/sympy/issues/11656

Thx. Cya.

