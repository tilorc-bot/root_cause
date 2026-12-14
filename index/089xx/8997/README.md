# 8997: The ufuncify numpy and cython backends may have too much overhead

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8997](https://github.com/sympy/sympy/issues/8997) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2015-02-15 |
| **Updated** | 2017-06-22 |

## Body

Check out this gist:

http://nbviewer.ipython.org/gist/moorepants/ae16ef9d87eca0af72a9

It compares numba, numpy, and ufuncify. Our numpy and cython backends must have too much overhead as they should be comparable to the f2py backend and numba. They should definitely be faster than the pure numpy, but they aren't.

