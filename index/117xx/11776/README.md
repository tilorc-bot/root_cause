# 11776: jn(0, 0) giving nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11776](https://github.com/sympy/sympy/issues/11776) |
| **State** | open |
| **Labels** | `Wrong Result`, `functions` |
| **Opened** | 2016-10-26 |
| **Updated** | 2021-07-04 |

## Body

Reported at https://stackoverflow.com/questions/40232986/spherical-bessel-transformation-using-sympy

`jn(0, 0)` remains unevaluated, but `jn(0, 0).rewrite(besselj)` and `jn(0, 0).evalf()` both give `nan`. The answer should be 1. 

