# 4305: Integer and Rational do not implement .args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4305](https://github.com/sympy/sympy/issues/4305) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2008-11-18 |
| **Updated** | 2021-11-19 |

## Body

bc.. I think for consistency we should implement Integer.args and Rational.args.
Currently they are not implemented and they do not return an exception neither

In [1]: Integer(1).args
Out[1]: ()

In [2]: Rational(1,2).args
Out[2]: ()

p. Original issue for "#4305":https://github.com/sympy/sympy/issues/4305: "http://code.google.com/p/sympy/issues/detail?id=1206":http://code.google.com/p/sympy/issues/detail?id=1206

p. Original author: "https://code.google.com/u/103948515893177094863/":https://code.google.com/u/103948515893177094863/

