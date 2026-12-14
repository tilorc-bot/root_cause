# 6927: Report versions of all external modules in test

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6927](https://github.com/sympy/sympy/issues/6927) |
| **State** | open |
| **Labels** | `Enhancement`, `Testing`, `imported` |
| **Opened** | 2013-05-17 |
| **Updated** | 2021-11-19 |

## Body

```
Currently, SymPy reports the version of Python and gmpy when running tests. It should also print the versions of optional external modules. Currently, these appear to be:
Cython
gmpy
gmpy2
IPython
matplotlib
numpy
psyco
py.test
pyglet
sage
scipy
theano

This would make it easier to debug issues involving external dependencies. The imports should probably be done at the end of the test run so that they don't affect the outcome of the tests.
```

Original issue for #6927: http://code.google.com/p/sympy/issues/detail?id=3828
Original author: https://code.google.com/u/111461499536629158271/

