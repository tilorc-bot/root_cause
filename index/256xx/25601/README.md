# 25601: Future of matrix mixin classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25601](https://github.com/sympy/sympy/issues/25601) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2023-08-28 |
| **Updated** | 2023-11-28 |

## Body

I'm not sure they are used now,
and it seems like those tests start to confuse new contributors

https://github.com/sympy/sympy/blob/5ea23d3483d8546d60494aba3e4363e3271d378c/sympy/matrices/tests/test_commonmatrix.py#L28-L82

Although they were public classes and intended by the original authors,
I am skeptical if they are easy to use or compose well now, rather than adding much more boilerplates.
The structure of `Matrix` had changed to the `RepMatrix`, so I'm not sure if they are relevant now.
However, it is not easy to deprecate things from SymPy, so we'd need to be careful from here.

- We can remove them from the tests because they can duplicate the tests.
- We can deprecate them in some ways like vendoring the old source code, and isolate from giving updates.
