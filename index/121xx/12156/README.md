# 12156: sympy doesn't simplify expressions with GoldenRatio

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12156](https://github.com/sympy/sympy/issues/12156) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2017-02-11 |
| **Updated** | 2019-03-12 |

## Body

For example simplify(GoldenRatio-1-1/GoldenRatio) does not evaulate to zero.
Sympy seems to treat GoldenRatio as just a constant, different to (1+sqrt(5))/2
