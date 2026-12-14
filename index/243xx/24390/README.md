# 24390: Incorrectly evaluated expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24390](https://github.com/sympy/sympy/issues/24390) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-14 |
| **Updated** | 2022-12-14 |

## Body

`sin(acos((98 - 14*cos(pi**2/2160))/(14*sqrt(50 - 14*cos(pi**2/2160)))))` gives `0`, but it is not `0`.
