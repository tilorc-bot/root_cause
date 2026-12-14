# 13625: solve has difficulty solving a slightly more complex trig function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13625](https://github.com/sympy/sympy/issues/13625) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2017-11-19 |
| **Updated** | 2021-08-21 |

## Body

This works:

```
th = sm.symbols('theta', real=True)
sm.solve(sm.sin(th) + sm.cos(th) + sm.sin(th) * sm.cos(th), th)
```

But this takes a long time to compute (haven't waited to see if it ever finishes):

```
a, b, c = sm.symbols('a b, c', real=True)
sm.solve(a * sm.sin(th) + b * sm.cos(th) + c * sm.sin(th) * sm.cos(th), th)
```

`solveset` throws an error about something not being a symbol.
