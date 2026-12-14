# 15384: What should be done with lambdastr?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15384](https://github.com/sympy/sympy/issues/15384) |
| **State** | open |
| **Labels** | `Needs Decision`, `printing`, `utilities.lambdify` |
| **Opened** | 2018-10-12 |
| **Updated** | 2018-10-31 |

## Body

As of https://github.com/sympy/sympy/pull/14713, `lambdastr` is no longer used by lambdify, because `lambdastr` generates a string for a lambda and lambdify generates a full Python function. 

Currently `lambdastr` isn't used anywhere. However, it might be used by user code. It isn't included in `__init__.py`, but isn't prefixed with an underscore either. 

One of the motivations of https://github.com/sympy/sympy/pull/14713 is to be able to generate non-expression code for functions (for instance, https://github.com/sympy/sympy/issues/15014). Once this starts happening, they will automatically stop working with `lambdastr`, unless some "expression-only" flag is used? 

Should we deprecate and remove `lambdastr`, or is it worth keeping around? 

CC @caley @bjodah 
