# 2429: solving square root with non-negative result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2429](https://github.com/sympy/sympy/issues/2429) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve` |
| **Opened** | 2013-09-02 |
| **Updated** | 2020-03-07 |

## Body

I think this should return one result rather than two:

```
from sympy import *
a,b=symbols("a,b",real=True,negative=False)
test=Eq(a**2,b)
test
-->  a**2 == b
solve(test,a)
--> [-sqrt(b), sqrt(b)]

```
I'm guessing there's a test for is_positive rather than testing not is_negative.

