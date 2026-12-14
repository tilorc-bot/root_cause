# 12979: Function.is_commutative should default to True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12979](https://github.com/sympy/sympy/issues/12979) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2017-07-16 |
| **Updated** | 2019-03-06 |

## Body

As discussed [here](https://github.com/sympy/sympy/pull/12945#issuecomment-315569262) the commutativity of Functions should probably not depend on the commutativity of the arguments. Perhaps it should just be True unless the function is declared to be non-commutative.
