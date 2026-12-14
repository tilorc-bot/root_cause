# 27250: GramSchmidt is really, really slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27250](https://github.com/sympy/sympy/issues/27250) |
| **State** | open |
| **Labels** | `Performance`, `domainmatrix`, `matrices` |
| **Opened** | 2024-11-12 |
| **Updated** | 2025-03-05 |

## Body

I tried applying Gram-Schmidt to construct an orthonormal basis of the following four vectors:

$$
\begin{bmatrix}  -1 + \frac{\sqrt{2}}{2} \\\\  \frac{1}{2} + \frac{\sqrt{2}}{2} \\\\  - \frac{\sqrt{2}}{2} - \frac{1}{2} \\\\  0 \end{bmatrix},
\begin{bmatrix}  -1 - \frac{\sqrt{2}}{2} \\\\  0 \\\\  0 \\\\  0 \end{bmatrix},
\begin{bmatrix}  \frac{\sqrt{2}}{2} \\\\  \frac{1}{2} \\\\  -\frac{1}{2} \\\\  \frac{1}{2} \end{bmatrix},
\begin{bmatrix}  - \frac{\sqrt{2}}{2} \\\\  \frac{\sqrt{2}}{2} \\\\  - \frac{\sqrt{2}}{2} \\\\  -\frac{1}{2} \end{bmatrix}
$$

I've been waiting for _hours_ for a result and don't know why it should take so long.  Here's my code:
```Python
from sympy import *

vecs = [
    Matrix([
        -1 + sqrt(2)/2,
        1/2 + sqrt(2)/2,
        -sqrt(2)/2 - 1/2,
        0,
    ]),
    Matrix([
        -1 - sqrt(2)/2,
        0,
        0,
        0,
    ]),
    Matrix([
        sqrt(2)/2,
        1/2,
        -1/2,
        1/2]),
    Matrix([
        -sqrt(2)/2,
        sqrt(2)/2,
        -sqrt(2)/2,
        -1/2,
    ]),
]
gs = GramSchmidt(vecs, True)
print(gs)
```
Am I doing something wrong, or is this slowness to be expected?  I'm running the SymPy 1.12 package that ships with Ubuntu Noble.
