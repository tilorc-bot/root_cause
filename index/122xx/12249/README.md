# 12249: Simple integral hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12249](https://github.com/sympy/sympy/issues/12249) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-03-04 |
| **Updated** | 2019-03-12 |

## Body


```
In [1]: import sympy
In [2]: z, mu, r = sympy.symbols(['z', 'mu', 'r'])
In [3]: sympy.integrate((z-r*mu)/(z**2+r**2-2*r*z*mu)**(sympy.S(3) / 2), mu)
<hangs>
```

seen on sympy 1.0.

Correct result is `(-r + mu*z)/(z**2*sqrt(r**2 - 2*mu*r*z + z^2))`

Originally reported on [Mathics mailing list](https://groups.google.com/forum/#!topic/mathics-users/HOvJR915ThQ).
