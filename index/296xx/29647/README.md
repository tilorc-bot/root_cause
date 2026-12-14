# 29647: stats: Cannot evaluate the probability to numbers. Random variable assumptions are inconsistent too.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29647](https://github.com/sympy/sympy/issues/29647) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-05 |
| **Updated** | 2026-04-05 |

## Body

`P` is an alias for `probability`
```Python
from sympy import *
from sympy.stats import (P, E, variance, density, characteristic_function,
                         where, moment_generating_function, skewness, cdf,
                         kurtosis, coskewness)
from sympy.stats.drv_types import (PoissonDistribution, GeometricDistribution,
                                   FlorySchulz, Poisson, Geometric, Hermite, Logarithmic,
                                    NegativeBinomial, Skellam, YuleSimon, Zeta,
                                    DiscreteRV)
X1 = Geometric('X1', Rational(1, 2))
X2 = Geometric('X2', Rational(1, 3))
P(X1 + X2 < 3) #returns some expression with summation and piecewises, should be 1/6
P(X1 + X2 > 3) #returns some expression with summation and piecewises
```
I could not find a way to make `P(X1+X2 <3)` just give a number. The expression itself DOES simplify to `1/6` assuming `n` is also an integer in its output though (checked by pen and paper). I could not find a way for sympy to output a number here.

Also, I am not sure if this is intended by how random variables are coded in sympy, but:
```Python
X1.is_real # True
X1.is_negative # None, should be False?
X1.pspace.domain # Domain: Contains(X1, Naturals)
```
The domain is correct, then `X1_is_negative` should be false here, unless I am missing something
