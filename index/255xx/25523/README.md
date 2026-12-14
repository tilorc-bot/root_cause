# 25523: Use @cython.ufunc in ufuncify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25523](https://github.com/sympy/sympy/issues/25523) |
| **State** | open |
| **Labels** | `codegen`, `utilities.autowrap`, `utilities.codegen` |
| **Opened** | 2023-08-16 |
| **Updated** | 2023-08-16 |

## Body

I just found out that Cython 3.0 has a new `@cython.ufunc` decorator that makes it really easy to generate ufuncs. We should use it in ufuncify. 

See the blog post by @thomasjpfan https://thomasjpfan.com/2023/08/quick-numpy-ufuncs-with-cython-30/
