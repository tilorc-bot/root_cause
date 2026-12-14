# 31480: Matrix.lll() does not raise DMRankError for a zero single-row matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31480](https://github.com/sympy/sympy/issues/31480) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-02 |
| **Updated** | 2026-12-09 |

## Body

With `SYMPY_GROUND_TYPES=python`:

```python
import os
os.environ["SYMPY_GROUND_TYPES"] = "python"

from sympy import Matrix

print(Matrix([[0]]).lll())
```

This prints `Matrix([[0]])` but should raise `DMRankError`, since the input does not have full row rank.

The [documentation for `DomainMatrix.lll()`](https://docs.sympy.org/latest/modules/polys/domainmatrix.html#sympy.polys.matrices.domainmatrix.DomainMatrix.lll) specifies that `DMRankError` should be raised for matrices with linearly dependent rows.

For comparison, the following correctly raises `DMRankError`:

```python
Matrix([[1, 0], [0, 0]]).lll()
```

The implementation in
[sympy/polys/matrices/lll.py](https://github.com/sympy/sympy/blob/master/sympy/polys/matrices/lll.py)
detects rank deficiency by catching `ZeroDivisionError`. However, no division takes place for a single-row matrix.

This could be fixed by explicitly checking for a zero squared Gram-Schmidt norm during initialisation:

```python
g_star[i] = dot_rows(y_star, y_star, (i, i))
if not g_star[i]:
    raise DMRankError(linear_dependent_error)
```


