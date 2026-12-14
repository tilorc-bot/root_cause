# 7524: Use x > y => x + y + z = 0 for z positive transformation in solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7524](https://github.com/sympy/sympy/issues/7524) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2014-05-25 |
| **Updated** | 2020-03-08 |

## Body

See http://stackoverflow.com/a/23846630/161801. One way to solve inequalities is to translate `x > y` into `x + y + z = 0`, where `z` is positive. 

The tricky part is translating the solution back, but if `z` appears linearly, one can just translate `expr + z` into `expr > 0`.

