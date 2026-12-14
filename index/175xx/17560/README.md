# 17560: Add a _dsolve function for internal use

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17560](https://github.com/sympy/sympy/issues/17560) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-09-01 |
| **Updated** | 2020-03-07 |

## Body

Currently dsolve sometimes returns an Eq and sometimes a list of Eq. This is awkward to use particularly internally for recursive calls to dsolve. We should add a _dsolve function that is called by dsolve after processing default arguments and that always returns a list. Then recursive calls can use _dsolve and know that they will always get a list. Also this avoids double-processing arguments. Internally we should use list of Eq everywhere so that there is no need to check e.g. `if isinstance(sol, Eq)`.

See also #15707 and #15995.

CC @RituRajSingh878 
