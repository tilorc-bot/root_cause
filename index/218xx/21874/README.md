# 21874: Stats module: Expectation of a compound pspace inside a product pspace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21874](https://github.com/sympy/sympy/issues/21874) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2021-08-14 |
| **Updated** | 2021-08-15 |

## Body

This is just a note for when we overhaul the stats module eventually.

While starting the planning phase for the overhaul #20643, I found a bug in the most commonly used function in the stats module.

https://github.com/sympy/sympy/blob/340157811414e1891ee8cd2984150d70f3d57d3d/sympy/stats/rv.py#L633-L635

This function tries to create a probability space based on the expression that it is given. Now, the function returns the first `CompoundPspace` if it can find one. However, what if there are other spaces as well?

I had a quick test. What if we had a typical compound distribution like the normal-normal model (where the mean of the a normal distribution is itself a normal distribution). Now we know that the `pspace` function will return the first compound distribution it finds and ignores every other one. So let's just add in another one by multiplying it. It is important to note that if at least one of two independent random variables has a zero mean, their product has a zero mean because E(XY) = E(X)E(Y) = 0.

```python
from sympy.stats import *

mu = Normal('mu', 1, 1)
X = Normal('X', mu, 1)
Y = Normal('Y', 0, 1)
expr = X*Y
print(E(expr))
```

This prints `Y` instead of `0`. This is because when deciding the pspace, it completely ignores the fact that Y is random and returns the first compound distribution (X in this case) that it can find.
