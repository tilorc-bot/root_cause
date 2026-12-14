# 17697: Remove manual precision adjustments in evalf?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17697](https://github.com/sympy/sympy/issues/17697) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-10-04 |
| **Updated** | 2019-10-04 |

## Body

While investigating the test failing in #16288, I found that there are some difference between the precision specifications even if sympy and mpmath both have the binary precision set as same.

```python3
from mpmath import ff as mpmath_ff
import mpmath
from sympy import *

x =  -0.9910348979719856
k =  -2.026640039881954

print(ff(x, k)._mpf_)
print(mpmath_ff(x, k)._mpf_)
```
```
(0, 1922347839804885, -44, 51)
(0, 7689391359219539, -46, 53)
```

I see `evalf` module is doing some manual precision adjustments like `evalf(self, prec + 4, options)`,
But most of the code in the module are too old. If mpmath had been moved out of sympy long ago, should such precision adjustments be removed?
