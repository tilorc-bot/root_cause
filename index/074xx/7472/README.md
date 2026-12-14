# 7472: should all plot variants use the same default ranges?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7472](https://github.com/sympy/sympy/issues/7472) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2014-05-06 |
| **Updated** | 2026-03-21 |

## Body

`plot` uses +/-10 whereas `plot_implicit` uses +/-5. Is there a reason for this or should the ranges be unified? (I would vote for using +/- 5.)

