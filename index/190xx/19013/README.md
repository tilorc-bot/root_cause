# 19013: Error in plot of trigo expressions which can be simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19013](https://github.com/sympy/sympy/issues/19013) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-03-29 |
| **Updated** | 2020-03-30 |

## Body

Problems with the plot of `exp = csc(x)**2 - cot(x)**2`: 
1. The plot is along `f(x) = 0` but it should be around `f(x) = 1`
2. There are spikes at x = multiples of pi

It should be a straight line along `f(x) = 1` because it can be simplified to `exp = 1`

```
from sympy.functions import *
from sympy.abc import *
from sympy import plot

exp = csc(x)**2 - cot(x)**2
plot(exp)
```
The above code returns this plot:
![Figure_1](https://user-images.githubusercontent.com/20184115/77859825-264c9480-7229-11ea-895e-2af016df711c.png)

