# 29355: Feature request: Support matrix derivative of the determinant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29355](https://github.com/sympy/sympy/issues/29355) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-09 |
| **Updated** | 2026-03-09 |

## Body

Consider this:

```
n = Symbol('n', integer=True, positive=True)
mat = MatrixSymbol('Sg', n, n)

# this works - returns Identity matrix as expected
diff(trace(mat), mat)

# this is analogical but doesn't work. Returns the unevaluated expression
diff(det(mat), mat)

# expected output: A symbolic representation of the cofactor matrix (a.k.a. the adjugate transpose) or an equivalent

```

Note: `cofactor_matrix()` and `adjugate()` are implemented on the `Matrix` type, but not on a `MatrixSymbol`. This likely needs to be added to solve this.

see also: https://www.matrixcalculus.org/
