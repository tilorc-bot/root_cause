# 21450: `Prefix` does not get simplified sometimes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21450](https://github.com/sympy/sympy/issues/21450) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2021-05-10 |
| **Updated** | 2021-05-19 |

## Body

To reproduce:

```python
from sympy import *
import sympy.physics.units as SI

n = Mul(Float('4.5421717940215937e-6', precision=53), Add(Float('100000000.0', precision=53), Mul(Integer(-1), Float('50471.0', precision=53), SI.kilo)), Pow(SI.kilo, Integer(-1)))
simplify(n)
```

Output:

```
(454.217179402159-0.229247952616064*Prefix(kilo,k,3,10))*Prefix(milli,m,-3,10)
```

Expected:

A number, not an expression

Mildly related to #18988


