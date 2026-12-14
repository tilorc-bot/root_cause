# 19527: How should LaTeX parser parse a(b+c)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19527](https://github.com/sympy/sympy/issues/19527) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2020-06-11 |
| **Updated** | 2024-09-11 |

## Body

We have arrived to this problem in https://github.com/sympy/sympy/pull/19466#issuecomment-642314183 that it's ambiguous to parse `a(b+c)` because it can either be a multiplication between `a` and `b+c` or a function named `a` applied to `b+c`.

I don't think that we can cope with this ambiguity, so I had a thought of providing an user option to define the behavior to prefer function or multiplication if such conflicts occur, such as a whole dictionary of flags like `{'a' : True}`.
but I don't even know that this idea is easy to implement with antlr, or if this brings some other ambiguity.
