# 6457: Integer('023') != Integer(023)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6457](https://github.com/sympy/sympy/issues/6457) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `parsing` |
| **Opened** | 2012-08-11 |
| **Updated** | 2021-11-19 |

## Body

The parser for Integer should probably not ignore a leading zero on an integer. Python interprets 023 as a binary representation (19) whereas Integer('023') gives 23. When Python gets a leading 0 on floats it ignores it, however:
```
>>> 01.2
1.2
>>> 023
19
```
The Integer parsing doesn't allow for '0x23' notation...perhaps it should just disallow a leading zero if what follows is not an integer. Or it could be made to correctly handle the alternate base representations of integers.

Original issue for #6457: http://code.google.com/p/sympy/issues/detail?id=3358
Original author: https://code.google.com/u/117933771799683895267/

