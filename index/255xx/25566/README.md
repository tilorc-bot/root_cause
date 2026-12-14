# 25566: reorganization & movement of functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25566](https://github.com/sympy/sympy/issues/25566) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-21 |
| **Updated** | 2023-08-22 |

## Body

This is opened per comment [here](https://github.com/sympy/sympy/pull/25534#issuecomment-1686707089).

A new file was created to contain files which cause circular import errors in `core` named `intfunc`. Files were moved 

* from core.power (isqrt, integer_log and integer_nthroot)
* from core.numbers (igcd, igcd2, igcd_lehmer, ilcm, igcdex, and mod_inverse)
* from ntheory.factor_ (trailing)

In addition, `num_digits` was added to `intfunc` as a new function.
