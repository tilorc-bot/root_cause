# 18530: Add new property for normal matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18530](https://github.com/sympy/sympy/issues/18530) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-01 |
| **Updated** | 2020-02-02 |

## Body

```python
def is_normal_matrix(self):
    """Checks if the matrix is a normal matrix.

    Examples
    ========

    >>> from sympy.matrices import Matrix
    >>> A = Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]])
    >>> A.is_normal_matrix
    True

    Notes
    =====

    A matrix $A$ is a normal matrix if and only if $A A^H = A^H A$

    This is also equivalent that $A$ is diagonalizable by a
    unitary matrix.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Normal_matrix
    """
    from sympy.core.logic import fuzzy_bool
    
    if not self.is_square:
        return False

    A = self
    AH = A.H
    return fuzzy_bool(Eq(A*AH, AH*A))
```

I've found an additional lemma that can be useful for finding matrix diagonalizability, without computing the eigenvectors.
I'm thinking of adding this as a separate property, and make use of this inside `is_diagonalizable` as well.
