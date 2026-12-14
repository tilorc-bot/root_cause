# 22081: Run simplification on unevaluated integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22081](https://github.com/sympy/sympy/issues/22081) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-09-12 |
| **Updated** | 2022-06-20 |

## Body

The following is to collect cases where an integral currently cannot be solved, but it can be solved after simplification is performed. The goal is to keep it condensed and efficient, so ideally we should not run `simplify`, but conditionally one specific simplification if the original integral does not evaluate and the simplification gives a different objective function.

Of course, there is a trade-off between trying the integral again, which may not lead to evaluation and the probability that it actually does evaluate.

In general, I do not think that it is a good idea to always simplify as this may take quite a bit of time and in some cases rewrite expressions into a form that actually cannot be evaluated.

### `trigsimp`
#19738
https://github.com/sympy/sympy/blob/3f8c8c2377cb8e0daaf8073e8d03ac7d87580813/sympy/utilities/tests/test_wester.py#L2422-L2426

### `expand`
#21711
