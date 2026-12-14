# 21000: factor inside sqrt or power not working

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21000](https://github.com/sympy/sympy/issues/21000) |
| **State** | open |
| **Labels** | `core`, `polys` |
| **Opened** | 2021-02-23 |
| **Updated** | 2021-02-23 |

## Body

Hi!
I would expect that factor with `deep = True` would work inside a sqrt or a power (as it works inside a logarithm), but it doesn't. Here a small example:

```
from sympy import *
mu_1, mu_2, tau, t, x = symbols("mu_1, mu_2, tau, t, x", positive = True, real = True)
a = 4*mu_1**2*mu_2**2 + x**2*(mu_1**2 - 2*mu_1*mu_2 + mu_2**2)
factor(a, deep = True)
# as expected
# 4*mu_1**2*mu_2**2 + x**2*(mu_1 - mu_2)**2
factor(log(a), deep = True)
# as expected
# log(4*mu_1**2*mu_2**2 + x**2*(mu_1 - mu_2)**2)
factor(sqrt(a), deep = True)
# not working
# sqrt(4*mu_1**2*mu_2**2 + mu_1**2*x**2 - 2*mu_1*mu_2*x**2 + mu_2**2*x**2)
factor((a)**2, deep = True)
# not working
#(4*mu_1**2*mu_2**2 + mu_1**2*x**2 - 2*mu_1*mu_2*x**2 + mu_2**2*x**2)**2
factor((a)**.5, deep = True)
# not working
# (4*mu_1**2*mu_2**2 + mu_1**2*x**2 - 2*mu_1*mu_2*x**2 + mu_2**2*x**2)**0.5
```

