# 19793: CompoundDistribution raises error for some parameter values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19793](https://github.com/sympy/sympy/issues/19793) |
| **State** | open |
| **Labels** | `concrete`, `integrals`, `stats` |
| **Opened** | 2020-07-17 |
| **Updated** | 2020-07-18 |

## Body

Hey guys.

Recently there was a merge [https://github.com/sympy/sympy/pull/19648](url) adding "CompoundDistribution" objects and allowing for nice ways to calculate it's expected values.

I used Bernoulli distribution and some `n` values for me broke the code.

This Scenario works find and outputs `3901.5`
```
from sympy.stats import *
from sympy import N

a = Binomial('binom', 17, 0.9)
b = Gamma('gamma', a, 255)

E(b)
```

This Scenario throws `TypeError: bad operand type for abs(): 'FracElement'`

```
a = Binomial('binom', 177, 0.9)
b = Gamma('gamma', a, 255)

E(b)
```


