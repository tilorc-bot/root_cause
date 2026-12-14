# 26943: evaluate substitution machinery used for `heurisch`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26943](https://github.com/sympy/sympy/issues/26943) |
| **State** | open |
| **Labels** | `integrals.heurisch` |
| **Opened** | 2024-08-10 |
| **Updated** | 2024-08-10 |

## Body

There were many observations about what is wrong with using `subs` in the PR [here](https://github.com/sympy/sympy/pull/26935). Something more literal for `heurisch` (and perhaps any internal substitution in SymPy?) might be needed.
