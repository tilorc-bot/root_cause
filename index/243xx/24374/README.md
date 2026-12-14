# 24374: Missing/incorrect evaluations of hypergeometric function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24374](https://github.com/sympy/sympy/issues/24374) |
| **State** | open |
| **Labels** | `functions`, `integrals.meijerg` |
| **Opened** | 2022-12-12 |
| **Updated** | 2026-09-05 |

## Body

When I'm working on #24176 I notice the rewrite of tan to hyper does not equal the reciprocal of the rewrite of cot.
tan rewrite to hyper: https://functions.wolfram.com/ElementaryFunctions/Tan/26/01/
cot rewrite to hyper: https://functions.wolfram.com/ElementaryFunctions/Cot/26/01/
I don't see any implementation of evaluating hypergeometric functions, is this a new issue?
