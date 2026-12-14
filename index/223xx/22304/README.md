# 22304: Issue to track 2 new Xfail tests in test_body

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22304](https://github.com/sympy/sympy/issues/22304) |
| **State** | open |
| **Labels** | `physics.vector` |
| **Opened** | 2021-10-17 |
| **Updated** | 2022-09-23 |

## Body

test_orient_space_fixed and test_orient_body_fixed tests in test_body have been made Xfail in PR #21988.
This is a temporary change to let the test pass until a new version of symengine is released with the fix requested in symengine/symengine.py#372 and symengine/symengine.py#369

This bit of code in orient_body_fixed and orient_space_fixed functions in frame.py fails when running symengine tests.

https://github.com/sympy/sympy/blob/586e74aa2ea3b8b8a8924981cf1ac6204f2e746a/sympy/physics/vector/frame.py#L883-L891

cc - @sidhu1012 
