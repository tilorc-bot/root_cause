# 27640: Memoizing derivative and integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27640](https://github.com/sympy/sympy/issues/27640) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-21 |
| **Updated** | 2025-02-22 |

## Body

Any chance we can add an option for memoization to integration and differentiation?

I have extremely long recursive expressions that incorporate recursive integration and differentiation and memoization has speed them up almost 4x. 

Here's my memoization monkey patch: 

```
import sympy as sp
from sympy import diff as original_diff, integrate as original_integrate
from functools import lru_cache

# Memoize the diff function using lru_cache.
@lru_cache(maxsize=50000)
def memoized_diff(expr, *symbols, **kwargs):
    # Note: Ensure that 'expr' and other arguments are hashable.
    return original_diff(expr, *symbols, **kwargs)

# Memoize the integrate function similarly.
@lru_cache(maxsize=50000)
def memoized_integrate(expr, *symbols, **kwargs):
    return original_integrate(expr, *symbols, **kwargs)

# Monkey-patch the sympy functions with the memoized versions.
sp.diff = memoized_diff
sp.integrate = memoized_integrate

```
