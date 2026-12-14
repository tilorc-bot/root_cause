# 20141: Bug using numpy array as argument for Normal distribution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20141](https://github.com/sympy/sympy/issues/20141) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2020-09-24 |
| **Updated** | 2020-09-29 |

## Body

Minimal example:

```
import numpy as np
from sympy.stats import Normal
Y = Normal('Y', np.zeros(10), np.ones(10))
```
Raises:

```
   2746     @staticmethod
   2747     def check(mean, std):
-> 2748         _value_check(std > 0, "Standard deviation must be positive")
   2749 
   2750     def pdf(self, x):

TypeError: '>' not supported between instances of 'ImmutableDenseNDimArray' and 'int'
```
