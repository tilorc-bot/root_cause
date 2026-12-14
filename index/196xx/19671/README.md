# 19671: .stats P looped

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19671](https://github.com/sympy/sympy/issues/19671) |
| **State** | open |
| **Labels** | `Could Close`, `stats` |
| **Opened** | 2020-06-29 |
| **Updated** | 2020-07-25 |

## Body

This takes ages to run. I put numbers and it works.
```
from sympy import *
from sympy.stats import *

m1,m2,s1,s2 = symbols('\mu_1, \mu_2, \sigma_1, \sigma_2')

x1 = Normal('x_1', m1,s1)
x2 = Normal('x_2', m2,s2)

P(x1>x2)
```
This loops

```
from sympy import *
from sympy.stats import *

m1,m2,s1,s2 = symbols('\mu_1, \mu_2, \sigma_1, \sigma_2')

x1 = Normal('x_1', 0,1)
x2 = Normal('x_2', 0,1)

P(x1>x2)
```

This doesn't
