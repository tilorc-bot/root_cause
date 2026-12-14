# 20013: Deprecate sets for lambdify argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20013](https://github.com/sympy/sympy/issues/20013) |
| **State** | open |
| **Labels** | `Deprecation Removal` |
| **Opened** | 2020-08-28 |
| **Updated** | 2020-09-06 |

## Body

Lambdify had previously allowed unordered iterables such as `set` for its signature, but since it had implicitly causes problems for the users that the function is called with ambiguous signature, we may deprecate them than keeping them as *use at your own risk* status.

We have considered other ideas like sorting the lambdify signature, but we have found that it is not possible to have a generalized way to order every possible symbols that sympy have. So we have to deprecate it.

Reference #19792
