# 30908: manualintegrate gives an incorrect result for a positive symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30908](https://github.com/sympy/sympy/issues/30908) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-31 |
| **Updated** | 2026-10-31 |

## Body

manualintegrate returns an incorrect antiderivative for this example:

```python
from sympy import *
from sympy.integrals.manualintegrate import manualintegrate

x = Symbol('x', positive=True)
f = x/sqrt(x**2 + 2*x + 1) + log(x)/(x*sqrt(log(x)**2 + 2*log(x) + 1))

F = manualintegrate(f, x)
print((diff(F, x) - f).subs(x, Rational(1, 10)).evalf())
```

```
15.3540832822132
```

This should be 0. The result is incorrect for x below 1/e. Without positive=True, the same example works correctly. integrate(f, x, manual=True) produces the same issue.

I suspect this is caused by the memoization added in #30311. The cache key replaces the integration variable with _cache_dummy, which does not preserve its assumptions. As a result, a rule derived using the assumption that x is positive can be reused after substituting log(x), where the corresponding expression is not necessarily positive.

This was also discussed during the review of #30311:
https://github.com/sympy/sympy/pull/30311#issuecomment-5482477514

Tested on master (a11605ca93).

