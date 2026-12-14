# 6467: Add binomial expansion for non integer powers: (a+b)^p, where p is non integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6467](https://github.com/sympy/sympy/issues/6467) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `series` |
| **Opened** | 2012-08-20 |
| **Updated** | 2021-11-19 |

## Body

The difference wrt to binomial expansion for integer powers is that (a+b)^5 is a finite sum, while (a+b)^0.5 is an infinite sum ( http://www.pa.msu.edu/~stump/app.pdf )

The expansion is more interesting when it becomes like this (1+a)^0.5 because it allows to avoid computing noninteger powers (useful for example in fixed-point implementations)


Original issue for #6467: http://code.google.com/p/sympy/issues/detail?id=3368
Original author: https://code.google.com/u/cristeab/

