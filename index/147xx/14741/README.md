# 14741: Make subs() accept equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14741](https://github.com/sympy/sympy/issues/14741) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-05-24 |
| **Updated** | 2020-05-12 |

## Body

Currently, arguments to `subs()` have to be either tuples or in a dictionary. How about also allowing equations, defined as e.g. `eq1 = Eq(y, x)`. All that needs to be done is to check the arguments, and if there is an equation, convert it either to `{eq1.lhs: eq1.rhs}` or `(eq1.lhs, eq1.rhs)`. This is related to https://stackoverflow.com/questions/20826969/awkward-substitution-in-sympy
