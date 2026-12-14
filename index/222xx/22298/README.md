# 22298: print functions that shadow Python function like Python functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22298](https://github.com/sympy/sympy/issues/22298) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2021-10-17 |
| **Updated** | 2022-01-19 |

## Body

For purpose of drawing less attention to themselves (and for easier test writing) we could print `Min`, `Max`, `Abs`, `Pow` as `min`, `max`, `abs`, `pow`. This would require a change in the string printer.
