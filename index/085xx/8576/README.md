# 8576: test_args should have tests for all acceptable arg types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8576](https://github.com/sympy/sympy/issues/8576) |
| **State** | open |
| **Labels** | `Testing`, `core` |
| **Opened** | 2014-12-08 |
| **Updated** | 2019-03-23 |

## Body

Test args makes sure that args are properly turned into Basic types, but there is no enforcement that all args that are possible as input to create an object are actually tested. In #8570 I found that a list was making it through instantiation. If GeometricEntity's test had tested a list the error would have been caught.

I'm not sure of the best way to make sure that this isn't happening for other objects. A note about adding a new class type to SymPy and what is required including _what sort of tests should be added to test_args_ would be a good idea if it hasn't already been done.

