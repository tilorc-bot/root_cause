# 7567: rref() gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7567](https://github.com/sympy/sympy/issues/7567) |
| **State** | open |
| **Labels** | `floats`, `matrices` |
| **Opened** | 2014-06-06 |
| **Updated** | 2019-04-07 |

## Body

If I use rref() on this matrix
A = Matrix([[6,22,13,18,1],[8,30,17,24,0],[7,26,15,21,0.5],[3,10,7,9,2.5]])
I get the wrong result
A.rref() = 
1  0   4    3   0
0  1  -1/2  0   0
0  0   0    0  1.0
0  0   0    0   0
The pivot indices are [0, 1, 4].

The correct output should be
1  0   4    3   7.5
0  1  -1/2  0   -2
0  0   0    0   0
0  0   0    0   0
and the correct pivot indices should be [0, 1].

Any idea? I use sympy 0.7.3 with Python 3.3.2.

