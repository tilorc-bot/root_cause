# 14356: Should (oo + I*oo).is_finite be False?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14356](https://github.com/sympy/sympy/issues/14356) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-02-28 |
| **Updated** | 2019-02-26 |

## Body

This issue arose in https://github.com/sympy/sympy/pull/14229 which converts `exp(I*pi/4)` to `sqrt(2)/2 + sqrt(2)*I/2` thus transforming `exp(I*pi/4)*oo` to `oo + I*oo`. Then `floor(exp(I*pi/4)*oo)` will raise an exception instead of returning the argument unevaluated.
