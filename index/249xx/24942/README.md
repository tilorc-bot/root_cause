# 24942: Jordan form hangs for a 3x3 matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24942](https://github.com/sympy/sympy/issues/24942) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2023-03-20 |
| **Updated** | 2025-06-28 |

## Body

Minimal reproducible example:

    A = Matrix([[-3, 1, 2], [1, -1, 0], [1, 0, -2]])
    A.jordan_form()

This unfortunately hangs from some reason... (Despite the fact that the matrix is only 3x3, so this could be even solved analytically.) Wolfram Alpha [gives](https://www.wolframalpha.com/input?i=jordan+form+%7B%7B-3%2C+1%2C+2%7D%2C+%7B1%2C+-1%2C+0%7D%2C+%7B1%2C+0%2C+-2%7D%7D) a result.
