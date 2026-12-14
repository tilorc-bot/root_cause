# 26378: Relational simplification limitation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26378](https://github.com/sympy/sympy/issues/26378) |
| **State** | open |
| **Labels** | `core.relational`, `simplify` |
| **Opened** | 2024-03-20 |
| **Updated** | 2024-03-26 |

## Body

Consider `a > 0` and `b > 0` then `a/(a+b)` is between 0 and 1, however this, to sympy, is more or less obvious, depending on how we manipulate the expression:

![image](https://github.com/sympy/sympy/assets/998040/5342c8ae-a5f3-440e-bc6a-2655ccce2913)

Side notes:
- I think I have observed that Relational are better simplified when one hand side is zero.
