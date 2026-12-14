# 6916: test subprocesses miss interpreter args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6916](https://github.com/sympy/sympy/issues/6916) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2013-05-12 |
| **Updated** | 2021-11-19 |

## Body

```
When the tests are run, a subprocess is created using sys.executable, however this misses command line arguments to the interpreter.

For example, when running the tests in PyPy, one might act as follows

$ pypy --jit off
>>>> import sympy
>>>> sympy.test()   # launches subprocesses to run tests

This won't work because sys.executable is simply the path to PyPy (e.g. '/usr/bin/pypy'), and hence subprocess.call([sys.executable, ...]) looses the fact that PyPy's JIT should be disabled for these tests.
```

Original issue for #6916: http://code.google.com/p/sympy/issues/detail?id=3817
Original author: https://code.google.com/u/112918650760032074337/

