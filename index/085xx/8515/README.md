# 8515: Why is rational=True the default in solve?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8515](https://github.com/sympy/sympy/issues/8515) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2014-11-24 |
| **Updated** | 2020-03-08 |

## Body

At http://stackoverflow.com/a/27085683/161801, solve hangs unless rational=False. I've seen other places where solve does the wrong thing unless rational=False? Why is rational=True the default? In what cases does solve do better if rational=True?

