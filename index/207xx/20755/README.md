# 20755: Expected Value of the Absolute Value of Some Trig Functions Fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20755](https://github.com/sympy/sympy/issues/20755) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2021-01-06 |
| **Updated** | 2021-01-24 |

## Body

I found an edge case that fails for expected values of `Abs(tan(x))`.

sympy version: 1.8.dev

```python
from sympy import *
from sympy import stats

U = stats.Uniform('U', -1, 1)
stats.E(Abs(tan(U)))  # raises TypeError: Invalid comparison of non-real zoo

stats.E(Abs(1 / cot(U)))  # this succeeds and yields the correct answer
```

This also fails for

```python
stats.E(Abs(sec(U)))  # fails
stats.E(Abs(1 / cos(U)))  # this succeeds but gives the wrong answer (0 instead of ~1.226)
# it should also be noted that E(Abs(cos(U))) gives the wrong answer...(0 instead of ~0.841)

stats.E(Abs(csc(U)))  # fails
stats.E(Abs(1 / sin(U)))  # but this succeeds

stats.E(Abs(acot(U)))  # this succeeds but gives the wrong answer (0 instead of ~1.131)
stats.E(Abs(Piecewise(
    ((pi / 2) - atan(U), U >= 0),
    (-atan(U) - (pi / 2), True)
)))  # this succeeds and gives the right answer (this is equivalent to acot)
```

Hyperbolic and ~~inverse trig functions~~ seem fine empirically. _edit_: this was written before I saw `acot` fail in practice
