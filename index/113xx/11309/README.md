# 11309: matrix diagonalize and eigenvalue calculation doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11309](https://github.com/sympy/sympy/issues/11309) |
| **State** | open |
| **Labels** | `Performance`, `matrices`, `polys` |
| **Opened** | 2016-06-28 |
| **Updated** | 2023-07-31 |

## Body

Here is an example of the error.

``` python
>>> res
Matrix([
[         0, -sqrt(2)/2, -sqrt(2)/2,       -1/2,               sqrt(3)/2,            0,         0,                        0],
[ sqrt(2)/2,          0,          0,         -1,                       0,            0,         0,                        0],
[ sqrt(2)/2,          0,          0,       -1/2,              -sqrt(3)/2,            0,         0,                        0],
[       1/2,          1,        1/2,          0,                       0,            0,        -1,                sqrt(2)/2],
[-sqrt(3)/2,          0,  sqrt(3)/2,          0,                       0, -2*sqrt(3)/3, sqrt(3)/3, -2*sqrt(3)/3 - sqrt(6)/6],
[         0,          0,          0,          0,             2*sqrt(3)/3,            0,         0,               -sqrt(2)/2],
[         0,          0,          0,          1,              -sqrt(3)/3,            0,         0,                     -1/2],
[         0,          0,          0, -sqrt(2)/2, sqrt(6)/6 + 2*sqrt(3)/3,    sqrt(2)/2,       1/2,                        0]])
>>> res.eigenvals()
{}
>>> p,d = res.diagonalize()
>>> p
Matrix(8, 0, [])
>>> d
Matrix(0, 0, [])
```

