# 18710: Matrix slicing works, but addition to it returns error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18710](https://github.com/sympy/sympy/issues/18710) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-22 |
| **Updated** | 2020-11-07 |

## Body

Hello!
I try:
```python
import sympy as sy
sy.init_printing()  # I use Jupyter Lab
M = sy.Matrix(6,6,range(36))
M[[3,5],[3,5]]
```
Matrix slicing works fine. I'd like to add matrix to this slice:
```python
K = sy.Matrix([
    [1, -1],
    [-1, 1]
])
M[[3,5],[3,5]] += K
```
I got an error: `Invalid index a[[3, 5]]`
I can't understand, why slicing works, but matrix addition &mdash; not. Is this a bug?

P.S.: `M[[3,5],[3,5]] = K` doesn't works too (`Invalid index a[[3, 5]]`).
