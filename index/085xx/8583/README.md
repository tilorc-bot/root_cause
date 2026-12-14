# 8583: do not evaluate Summation of Piecewise that has a 0 condition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8583](https://github.com/sympy/sympy/issues/8583) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf`, `functions.elementary.piecewise` |
| **Opened** | 2014-12-08 |
| **Updated** | 2019-03-23 |

## Body

Expressions like those in #8321 (having a 0 condition in the Piecewise) should remain unevaluated until the doit method knows how to rewrite such expressions. See esp. [this](https://github.com/sympy/sympy/issues/8321#issuecomment-62160736)

