# 31748: ask(Q.positive_definite(A.T * M * A)) returns True for wide A

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31748](https://github.com/sympy/sympy/issues/31748) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-13 |
| **Updated** | 2026-12-13 |

## Body

Calling `ask(Q.positive_definite(A.T * M * A))` currently returns `True` when `A` has more columns than rows (a wide matrix), when `Q.positive_definite(M)` and `Q.fullrank(A)` are given.

```python
from sympy import Q, ask
from sympy.matrices.expressions import MatrixSymbol

A = MatrixSymbol('A', 2, 3)   # wide: 2 rows, 3 columns
M = MatrixSymbol('M', 2, 2)

ask(Q.positive_definite(A.T * M * A), Q.positive_definite(M) & Q.fullrank(A))
```
**Output**
```python
True
```
**Expected**
```python
False
```

- If `A` has shape `(m, n)` with `m < n`, then `A.T * M * A` is an `n × n` matrix with `rank(A.T * M * A) <= rank(A) <= m < n`. Because it is always singular, it cannot be positive definite and should return `False`. (Full rank for a wide `A` only means full row rank, which is insufficient here; the congruence shortcut needs full column rank. The same applies to `A.T * A.`) Note `sympy/assumptions/tests/test_matrices.py` currently `asserts` this wide case is `True`.
