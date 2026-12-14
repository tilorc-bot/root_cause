# 20920: For certain functions, convexity can't be determined or gives wrong results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20920](https://github.com/sympy/sympy/issues/20920) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2021-02-07 |
| **Updated** | 2022-07-10 |

## Body

1. When a function is piecewise or involves Min or Max, SymPy's `is_convex` method can fail to find that function's convexity.

    For example, the following concave functions cause `is_convex` to fail:

    `Min(S.Half, x)`, `Min(x, 1-x)`, `Min(x, 1-x)/2`.

    This is perhaps because their second derivatives involve `DiracDelta`, and at certain points of the function,
`DiracDelta` can't be evaluated, which causes trouble when finding the function's convexity.

    The issue is related to #20881.

2. Also, for other functions, a recursion depth error occurs even for relatively trivial functions.  Examples include the concave function `sqrt(1-x**2)` and `sqrt(x)`.

