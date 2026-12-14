# 10450: Manual integrate thread safety

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10450](https://github.com/sympy/sympy/issues/10450) |
| **State** | open |
| **Labels** | `SymPy Gamma`, `core.cache`, `integrals` |
| **Opened** | 2016-01-24 |
| **Updated** | 2019-03-20 |

## Body

The use of the cache as a global variable in:

https://github.com/sympy/sympy/blob/a57f3c43b9c86979ff7fe04d520bc404b94d859a/sympy/integrals/manualintegrate.py#L837

makes its usage inside SympyGamma an issue due to lack of thread safety.  Is there any way to restrict the scope of the cache variable? 

