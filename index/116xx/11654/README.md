# 11654: Solve: We can't request symbol when it depends of more than 1 eq and syms != system syms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11654](https://github.com/sympy/sympy/issues/11654) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, basically the title, if we request symbols if it depends of more than 1 eq and when symbols request don't are the full symbols in the system, and the system don't is solved:

```
>>> solve([Eq(x+y,1), Eq(x-y,1)], x)
[]
>>> solve([Eq(x,1), Eq(x+y,1)], x)
[]
>>> solve([x+y+z, x+y-z], x, y)
[]
This works (when only depend of one eq) (the system don't is simplified):
>>> solve([Eq(y,1), Eq(x+y,1)], x)
{x: -y + 1}
```

Thx. Cya.

