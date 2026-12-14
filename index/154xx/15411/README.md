# 15411: MatrixSymbol differentiation with explicit integer dimensions raises TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15411](https://github.com/sympy/sympy/issues/15411) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-10-21 |
| **Updated** | 2019-01-30 |

## Body

I decided to try out matrix symbol differentiation since it's awesome that sympy is getting support for it, and it being an experimental feature, of course I managed to break it:

```python
import sympy

def try_diff(n, m):
    X = sympy.MatrixSymbol('X', n, m)
    β = sympy.MatrixSymbol('β', m, 1)
    y = sympy.MatrixSymbol('y', n, 1)
    Σ = sympy.MatrixSymbol('Σ', n, n)
    ɛ = y - X * β
    print(sympy.diff(ɛ.T * Σ.I * ɛ, β))

try_diff(*sympy.symbols('n m', integer=True))
try_diff(10, 9)
```

The first `try_diff()` does not work in 1.3 (it incorrectly prints zero), so I tried with explicit integers (the second `try_diff()`) since that's what the docs use, and that raised a TypeError upon differentiation. Then I tried this with master, and the symbolic (n, m) version works fine. The TypeError however is present in master as well.
