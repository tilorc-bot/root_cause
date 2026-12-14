# 17941: PolynomialError in system solving

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17941](https://github.com/sympy/sympy/issues/17941) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-11-21 |
| **Updated** | 2019-11-22 |

## Body

`3e^(x)-2e^(y)=17, 5e^(e) +3e^(y)-41=0`
That's because in _invert_complex, system tries to create imageset of imageset.

Also,
For `3e^(x)-2e^(y)=17, 5e^(x) +3e^(y)-41=0` sympy outputs incorrect solution.
