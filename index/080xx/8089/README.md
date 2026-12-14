# 8089: Inconsistency in parsing unevaluated expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8089](https://github.com/sympy/sympy/issues/8089) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2014-09-23 |
| **Updated** | 2019-03-24 |

## Body

Sometimes parse_expr with evaluate=False evaluates when it shouldn't.  In the first four cases below, it correctly avoids evaluation.  However, in the last two examples with the subtraction, it evaluates the product or power.

In [17]: parse_expr("3_3", evaluate=False)
Out[17]: 3_3

In [18]: parse_expr("3_4", evaluate=False)
Out[18]: 3_4

In [19]: parse_expr("3**4", evaluate=False)
Out[19]: 3**4

In [20]: parse_expr("1+3_4", evaluate=False)
Out[20]: 1 + 3_4

In [21]: parse_expr("1+3**4", evaluate=False)
Out[21]: 1 + 3**4

In [22]: parse_expr("1-3*4", evaluate=False)
Out[22]: -12 + 1

In [23]: parse_expr("1-3**4", evaluate=False)
Out[23]: -81 + 1

