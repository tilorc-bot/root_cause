# 13094: trigsimp( ) keeps reconstructing CoordSys3D

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13094](https://github.com/sympy/sympy/issues/13094) |
| **State** | open |
| **Labels** | `matrices`, `simplify` |
| **Opened** | 2017-08-07 |
| **Updated** | 2019-03-01 |

## Body

Test `test_coordinate_vars` in `test_coordinate_vars` is very slow. This is probably due to the fact that `trigsimp` keeps calling the constructor of `CoordSys3D` in its `.xreplace( )` instructions.

Is it correct that `trigsimp( )` contains `.xreplace( )`? Should'nt `.trigsimp( )` only act on expressions (stopping the replacement recursion as soon as it meets an `AtomicExpr`)?
