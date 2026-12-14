# 21858: Solveset of an absolute value periodic function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21858](https://github.com/sympy/sympy/issues/21858) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-08-11 |
| **Updated** | 2021-08-14 |

## Body

`solveset` seems not able to solve absolute value periodic functions. For example:

```
from sympy import *

x = Symbol("x")

f = abs(sin(x))

solveset(diff(f), x, S.Reals)
```
returns an error. I then tried to unpack the absolute value into a piecewise function:

```
as_piece = Piecewise((sin(x), sin(x)>=0), (-sin(x), sin(x)<0))

solveset(diff(as_piece), x, S.Reals)
```
and again `solveset` cannot solve it. The interesting thing is that `solve` is able to solve `as_piece` but of course returns only the first two critical points as its output is not a set.

