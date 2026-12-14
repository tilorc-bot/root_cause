# 17514: Should `eval` sympify arguments?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17514](https://github.com/sympy/sympy/issues/17514) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-08-26 |
| **Updated** | 2019-08-26 |

## Body

No, because `__new__` sympifies so no need to do it twice.

Yes, because `eval` can be called directly as e.g., `sin.eval(x)`.

Currently, there is a mix of these in the code base. Can one claim that `eval` should only be used by library code so it is up to the programmer to make sure that the arguments are already sympified?
