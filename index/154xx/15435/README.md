# 15435: diff( ) should not call Derivative( )

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15435](https://github.com/sympy/sympy/issues/15435) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2018-10-28 |
| **Updated** | 2019-01-30 |

## Body

The `diff( )` function and the `.diff( )` method always call `Derivative( ... , evaluate=True)` to evaluate the derivative.

This does not make any sense. `Derivative` should only be called when creating unevaluated derivative objects.

I suggest that the code evaluating the derivative inside `Derivative` be transferred into `diff( )`.
