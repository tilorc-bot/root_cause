# 21461: Weird latex printing of the zero vector

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21461](https://github.com/sympy/sympy/issues/21461) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `vector` |
| **Opened** | 2021-05-11 |
| **Updated** | 2021-10-08 |

## Body

I find it misleading that the `latex_form` of the zero vector, `Vector.zero`, is '\mathbf{\hat{0}}' since the hat notation is usually reserved for unit vectors.  Should it be '\mathbf{0}' instead?
