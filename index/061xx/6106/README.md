# 6106: Positive and negative imaginary assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6106](https://github.com/sympy/sympy/issues/6106) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2012-01-16 |
| **Updated** | 2021-11-19 |

## Body

Although `p*oo` (where p is positive) will return as oo and `n*oo` (where n is negative) will return -oo, imaginary terms are not processed.  

If i, j, and k are imaginary, we want i_oo to give I_oo, i_j_oo to give -1_oo, i_j_k_oo to give -I_oo and i_j_k_I*oo to give oo.

Original issue for #6106: http://code.google.com/p/sympy/issues/detail?id=3007
Original author: https://code.google.com/u/117933771799683895267/

