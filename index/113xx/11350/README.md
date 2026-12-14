# 11350: UserWarning plot

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11350](https://github.com/sympy/sympy/issues/11350) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-07-06 |
| **Updated** | 2019-03-14 |

## Body

I tried to make the plot

```
from sympy import *
init_session()
plot(exp(-100*x)*sin(exp(100*x)))
```

And I received the following warning

```
UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
```

I am then reporting it as a bug. When I specify a range for the plot it works, though:

```
 plot(exp(-100*x)*sin(exp(100*x)), (x, 0, 1))
```

