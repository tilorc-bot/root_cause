# 8095: unevaluated expressions with True throw exception on display

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8095](https://github.com/sympy/sympy/issues/8095) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2014-09-25 |
| **Updated** | 2019-03-24 |

## Body

The following leads to an exception:

In [13]: parse_expr("True+1",evaluate=False)
AttributeError: 'BooleanTrue' object has no attribute 'as_coeff_Mul'

