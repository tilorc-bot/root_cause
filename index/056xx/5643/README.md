# 5643: Matrix(...)[i] for non-vector matrices should not be supported.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5643](https://github.com/sympy/sympy/issues/5643) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices` |
| **Opened** | 2011-07-06 |
| **Updated** | 2021-11-19 |

## Body

```
Matrix(...)[i] for non-vector matrices should not be supported, for i being an index or a slice.
It is currently implemented in the Matrix class, but it doesn't seem to be very useful.

Currently, 

In [1]: A = randMatrix(5,5)

In [2]: A
Out[2]: 
⎡17  11  2   66  93⎤
⎢                  ⎥
⎢69  99  38  5   88⎥
⎢                  ⎥
⎢98  84  69  16  31⎥
⎢                  ⎥
⎢74  16  4   36  6 ⎥
⎢                  ⎥
⎣61  22  11  78  26⎦

In [3]: A[2:7]
Out[3]: [2, 66, 93, 69, 99]

Out[3] does not make any elegant sense, IMO.
```

Original issue for #5643: http://code.google.com/p/sympy/issues/detail?id=2544
Original author: https://code.google.com/u/107298455532294735855/
Original owner: https://code.google.com/u/107298455532294735855/

