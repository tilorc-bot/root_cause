# 8996: Prints out answer for non-convergent integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8996](https://github.com/sympy/sympy/issues/8996) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-02-15 |
| **Updated** | 2019-03-22 |

## Body

The following being a non-convergent integral,  SymPy still prints out the answer.
`In [5]: integrate(1/(1-(sqrt(2))*sin(x)),(x,pi/3,pi/4))`

