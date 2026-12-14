# 27074: Sum ignores an undetermined value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27074](https://github.com/sympy/sympy/issues/27074) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-09-17 |
| **Updated** | 2024-09-19 |

## Body

When I have a sum which gives an undetermined expression for some n:
`rrr2 = sp.Sum((-exp(I*pi*m)*exp(-I*pi*n) + exp(-I*pi*m)*exp(I*pi*n))/(m - n), (n, -sp.oo, sp.oo))`

where m, n are integers, simplify() ignores the m = n case and simplifies everything to 0:
`simplify(rrr2)` -> 0

This should be NaN, because for all m != n the function is 0, for n = m it's 0/0.
