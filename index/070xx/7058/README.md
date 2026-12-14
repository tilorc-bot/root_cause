# 7058: Travis issues with dependencies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7058](https://github.com/sympy/sympy/issues/7058) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2013-08-05 |
| **Updated** | 2021-11-19 |

## Body

```
There are a few issues with the way we test dependencies in Travis:

- We just install a test in the base Python environment. But Travis does not have a bare Python environment. In particular, numpy is installed, so any issues that come up when it isn't (and btw right now there are some such test failures) are never shown.  We should install into a virtualenv, and then test. 

- Installing numpy, matplotlib, and gmpy from source (especially matplotlib) is too slow. The tests timeout. It's better now that we don't have to run 2to3 anymore, but it's still an issue. We need to figure out how to install from binary.
```

Original issue for #7058: http://code.google.com/p/sympy/issues/detail?id=3959
Original author: https://code.google.com/u/asmeurer@gmail.com/

