# 16231: not solving overdetermined system of linear equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16231](https://github.com/sympy/sympy/issues/16231) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-03-11 |
| **Updated** | 2019-03-13 |

## Body

I have posted this issue on stackoverflow where it was suggested this may be a bug (using v1.3).
[https://stackoverflow.com/questions/55102209/sympy-solving-overdetermined-system-of-linear-equations](url)

This works:

    from sympy import *
    x, y, z = symbols('x y z')
    matrix = Matrix([
        [1, 0, 0, symbols('A')],
        [0, 1, 0, symbols('B')],
        [0, 0, 1, symbols('C')]])
    linsolve(matrix, (x,y,z))

**output:** {(A, B, C)}

This doesn't work:

    x, y, z = symbols('x y z')
    matrix = Matrix([
        [1, 0, 0, symbols('A')],
        [0, 1, 0, symbols('B')],
        [0, 0, 1, symbols('C')],
        [2, 1, 0, symbols('D')]])
    linsolve(matrix, (x,y,z))

**output:** EmptySet()

WolframAlpha solves this without problems [(link)](https://www.wolframalpha.com/input/?i=1x%2B0y%2B0z%3DA,+0x%2B1y%2B0z%3DB,+0x%2B0y%2B1z%3DC,+2x%2By%3DD)

    D = 2 A + B, x = A, y = B, z = C
