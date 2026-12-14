# 30545: error when trying to obtain the limit x-> 0 for the sinc function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30545](https://github.com/sympy/sympy/issues/30545) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2026-09-20 |
| **Updated** | 2026-10-23 |

## Body

I have the follwing code:

````
import sympy as sp

x = sp.symbols('x', real=True)

sp.limit(sp.sin(x) / x, x, 0)  # evaluates to one as expected

sp.limit(sp.sinc(x), x, 0)      # produces an error
````

The first command `sp.limit(sp.sin(x) / x, x, 0)` results in 1 as expected but for the *mathematically equivalent* `
sp.limit(sp.sinc(x), x, 0)`, I obtain a *NotImplementedError: sinc has no _eval_as_leading_term routine* error.

My SymPy version is 1.14.0
