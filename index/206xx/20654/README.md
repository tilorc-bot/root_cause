# 20654: continuous_domain fails to detect discontinuity in some functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20654](https://github.com/sympy/sympy/issues/20654) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2020-12-23 |
| **Updated** | 2023-04-21 |

## Body

The following functions cause `continuous_domain` to incorrectly return [0, 1] even though they contain a point of discontinuity at 1/2.

```
In [1000]: from sympy.calculus.util import *
      ...: func=diff(Min(x,S(1)/2))
      ...: pprint(func)
      ...: pprint(continuous_domain(func, x, Interval(0,1)))
      ...: func=Piecewise((1,x<S(1)/2),(0,True))
      ...: pprint(func)
      ...: pprint(continuous_domain(func, x, Interval(0,1)))
      ...: func=Piecewise((0,x<S(1)/2),(1,True))
      ...: pprint(func)
      ...: pprint(continuous_domain(func, x, Interval(0,1)))
      ...: 
θ(1/2 - x)
[0, 1]
⎧1  for x < 1/2
⎨              
⎩0   otherwise 
[0, 1]
⎧0  for x < 1/2
⎨              
⎩1   otherwise 
[0, 1]
```

This issue gets in the way of the task of automatically finding how "smooth" a function is.

Notice also that `plot(func,(x,0,1))` does not show that these functions are discontinuous, but this is a secondary issue (#18455).


