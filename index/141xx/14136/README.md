# 14136: Increasing the scope of summation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14136](https://github.com/sympy/sympy/issues/14136) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-09 |
| **Updated** | 2019-02-26 |

## Body

For summation, SymPy uses Gosper's algorithm 
I have seen Karr's algorithm mentioned several times, but it has never been implemented due to it's difficulty
Would it be worthwhile implementing algorithms by Zeilberger and Petkovsek (and perhaps, related algorithms for q-series), which are far easier than Karr's algorithm
