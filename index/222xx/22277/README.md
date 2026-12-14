# 22277: Hardcoded "return" in the lambdify printer prevents multiline code in lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22277](https://github.com/sympy/sympy/issues/22277) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-10-14 |
| **Updated** | 2022-03-03 |

## Body

Currently, the lambdify printer uses a string with "return" in order to return the result of the expr it is trying to evaluate. This precludes e.g. multiline AST `CodeBlocks`. Instead, it should be using the AST `Return`
