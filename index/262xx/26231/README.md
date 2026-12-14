# 26231: On the speed difference between satisfiability problem and finding an assignment

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26231](https://github.com/sympy/sympy/issues/26231) |
| **State** | open |
| **Labels** | `logic`, `logic.algorithms` |
| **Opened** | 2024-02-14 |
| **Updated** | 2025-06-23 |

## Body

#25436

`sympy.logic.inference.satisfiable` is a function that solves the satisfiability problem.
Currently, `satisfiable` seeks a concrete assignment, but would checking for satisfiability be faster than that?
Experimentation is the only and sure way to find out about speed, but I am not likely to be able to tackle this anytime soon. I will keep it open as an issue for now.
