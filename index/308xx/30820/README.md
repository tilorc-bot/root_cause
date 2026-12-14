# 30820: evaluate=None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30820](https://github.com/sympy/sympy/issues/30820) |
| **State** | open |
| **Labels** | `core`, `core.sympify` |
| **Opened** | 2026-10-24 |
| **Updated** | 2026-10-24 |

## Body

From #13961

> non-denested Muls and Adds are the worst product of evaluate=False expressions. They seem to break almost everything, and they occur all the time with things like with evaluate(False). The real solution is "don't evaluate so much so that evaluate=False isn't needed", but I wonder if we shouldn't make it so that Mul and Add always denest even when evaluate=False.

It seems to me that there are two reasons evaluate=False is used: to keep things in a given order and/or to keep expressions from auto-evaluating in some way. Perhaps the latter could be accomplished by embedding "evaluate=False" objects only when necessary to keep them from evaluating, but otherwise terms/factors would be ordered normally.
