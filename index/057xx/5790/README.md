# 5790: Runtime of double sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5790](https://github.com/sympy/sympy/issues/5790) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `concrete`, `imported` |
| **Opened** | 2011-09-19 |
| **Updated** | 2021-11-19 |

## Body


In the following example the nested double sum

```
Sum(Sum(...,j),k)
```
finished instantaneously while the denested double sum

```
Sum(..., j, k)
```
takes forever. Also they yield two different results!

Original issue for #5790: http://code.google.com/p/sympy/issues/detail?id=2691
Original author: https://code.google.com/u/107490137238222069432/
Original owner: https://code.google.com/u/107490137238222069432/

