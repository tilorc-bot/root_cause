# 21766: solve breaks on certain repeated inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21766](https://github.com/sympy/sympy/issues/21766) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2021-07-21 |
| **Updated** | 2021-07-21 |

## Body

Hi everyone. Thanks for your work on sympy.

I came across an issue when trying to solve a system of equations, and I reduced it to the following example:
```
>>> solve([z + y/x, - (z + y/x)], [x, y, z])
Traceback (most recent call last):
...
NotImplementedError: no valid subset found

>>> solve([z + y/x, z + y/x], [x, y, z])
Traceback (most recent call last):
...
NotImplementedError: no valid subset found
```
I would have expected `x == -y/z` as an answer, and indeed, this is what sympy returns if the second (redundant) equation is removed:
```
>>> solve([z + y/x], [x, y, z])
[( -y/z, y, z )]
```

(I verified these tests on https://live.sympy.org/, but I came across them using sympy through sagemath.)
