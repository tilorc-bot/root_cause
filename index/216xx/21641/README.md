# 21641: Simplify hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21641](https://github.com/sympy/sympy/issues/21641) |
| **State** | open |
| **Labels** | `Performance`, `core`, `core.numbers`, `simplify` |
| **Opened** | 2021-06-19 |
| **Updated** | 2023-05-31 |

## Body

`simplify(65712362363534280139543*ln(49/50)/2441406250000000000)` is hanging. I guess it is because of coeff near `ln`.
