# 13022: apart() is very slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13022](https://github.com/sympy/sympy/issues/13022) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2017-07-22 |
| **Updated** | 2017-09-09 |

## Body

`apart(1/(x**2*(a + b*x)**10), x)` takes minutes to compute. Is it possible to optimize the function?

Mathematica:
![screen shot 2017-07-22 at 11 20 36](https://user-images.githubusercontent.com/15258498/28488793-d8ecdb6e-6ecf-11e7-9f12-b6014bb02c00.png)

