# 13996: x*DiracDelta(x) does not simplify to 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13996](https://github.com/sympy/sympy/issues/13996) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-01-23 |
| **Updated** | 2018-01-24 |

## Body

Neither `simplify`, nor `expand_func`, not other methods I tried could turn `x*DiracDelta(x)` into 0. 

Well, except for the absurd "integrate and then differentiate" trick. 

[Reported on Stack Overflow](https://stackoverflow.com/questions/48402981/simplification-of-dirac-delta-in-x%CE%B4x)
