# 26587: Manual Integrate cannot do (1/cos(x)) dx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26587](https://github.com/sympy/sympy/issues/26587) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-05-10 |
| **Updated** | 2025-12-05 |

## Body

When I run

```
import sympy as sp
from sympy.integrals.manualintegrate import integral_steps
x = sp.Symbol('x')
f = 1/sp.cos(x)
integral_steps(f, x)
```

I get `DontKnowRule(integrand=1/cos(x), variable=x)` even though this is simple integration of sec(x) which is already handled as this code 

```
import sympy as sp
from sympy.integrals.manualintegrate import integral_steps
x = sp.Symbol('x')
f = sp.sec(x)
integral_steps(f, x).eval()
```

yield `log(tan(x) + sec(x))`.

I believe the problem is that the function `rewrites_rule` in manual integrate does not do what it's supposed to do. 

```
def rewrites_rule(integral):
    integrand, symbol = integral

    if integrand.match(1/cos(symbol)):
        rewritten = integrand.subs(1/cos(symbol), sec(symbol))
        return RewriteRule(integrand, symbol, rewritten, integral_steps(rewritten, symbol))
```

The condition in this integral gives empty dictionary as there are no Wild variables to be matched so the RewriteRule is never executed. I think the issue can be easily fixed in many ways such as

1. substituting (1/cos) everywhere without the condition
2. checking integrand == 1/cos(symbol) directly

Not sure what is the best way to go but after discussion I can do a PR. 

Thanks.




