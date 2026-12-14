# 6841: rref very slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6841](https://github.com/sympy/sympy/issues/6841) |
| **State** | open |
| **Labels** | `Bug`, `Performance`, `imported`, `matrices`, `polys` |
| **Opened** | 2013-04-11 |
| **Updated** | 2020-03-17 |

## Body

Attached is the code I am trying to run. It is a large symbolic matrix that I am trying to find the rank of. It is taking an incredible long time (>1hr) to run and simplify=False is returning an incorrect answer. 

Is there a way to calculate the rank faster? Mathematica and Matlab both return with an answer in <1sec.

```
Original issue for #6841: http://code.google.com/p/sympy/issues/detail?id=3742
Original author: https://code.google.com/u/113724724977391122110/
Original owner: https://code.google.com/u/101069955704897915480/
```
