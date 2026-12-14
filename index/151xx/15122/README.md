# 15122: Feature Request: Differential Operator Notation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15122](https://github.com/sympy/sympy/issues/15122) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2018-08-22 |
| **Updated** | 2019-01-31 |

## Body

For example,

`D(x)*f(x)`

would produce a first derivative of `f` w.r.t. `x`, and

`D(x)**2*f(x)`

a second derivative, etc.

cf. [this StackOverflow answer](https://stackoverflow.com/a/16237073/1429450)
That solution isn't perfect, as setting non-commutivity of variables is required.
