# 31729: solve gives wrong results for Ne between dense matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31729](https://github.com/sympy/sympy/issues/31729) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-12 |
| **Updated** | 2026-12-12 |

## Body

```pycon
>>> from sympy import Matrix, Ne, solve, symbols, zeros
>>> x = symbols("x", real=True)
>>> condition = Ne(Matrix([x, -x]), zeros(2, 1))
>>> solution = solve(condition, x)
>>> solution
{x: 0}
>>> condition.subs(solution)
False
```

Adding a scalar constraint gives a wrong result in either input order.

```pycon
>>> solve([condition, x >= 0], x)
False
>>> result = solve([x >= 0, condition], x)
>>> result
(0 <= x) & Ne(x*(x - 1), 0)
>>> condition.subs(x, 1), result.subs(x, 1)
(True, False)
```

The vectors differ exactly when `x != 0`. The standalone result should be `Ne(x, 0)`, and both orders of the mixed system should describe `x > 0`. The equivalent scalar call returns `0 < x`.

```pycon
>>> solve([x >= 0, Ne(x, 0)], x)
0 < x
```

## Cause

- When `solve` visits the matrix `Ne` first, it replaces the relation with `lhs - rhs` and sets each entry to zero. In the mixed system, this step also leaves a zero placeholder that `reduce_inequalities` interprets as Boolean false. 
- When `x >= 0` comes first, `solve` dispatches to `reduce_inequalities` with the matrix relation intact. The reducer passes the matrix difference to `Poly`, which reads `[x, -x]` as polynomial coefficients and produces `x**2 - x`. This introduces the spurious exclusion of `x = 1`. 

## Proposed fix

As an interim fix, raise `NotImplementedError` for a top-level `Ne` with a dense matrix operand. Check the whole input before relational dispatch so either order raises the same exception. This also rejects some cases that currently give a correct result, such as a scalar inequality followed by a `1 × 1` matrix `Ne`. Full support would preserve the disjunction of the entrywise comparisons while solving the system.

```diff
diff --git a/sympy/solvers/solvers.py b/sympy/solvers/solvers.py
--- a/sympy/solvers/solvers.py
+++ b/sympy/solvers/solvers.py
@@ -48,3 +48,3 @@
 from sympy.matrices.exceptions import NonInvertibleMatrixError
-from sympy.matrices import Matrix, zeros
+from sympy.matrices import ImmutableDenseMatrix, Matrix, zeros
 from sympy.polys import roots, cancel, factor, Poly
@@ -896,2 +896,9 @@ def _sympified_list(w):
 
+    if any(
+        isinstance(fi, Ne)
+        and any(isinstance(arg, ImmutableDenseMatrix) for arg in fi.args)
+        for fi in f
+    ):
+        raise NotImplementedError("solve does not support Ne with dense matrix operands")
+
     # preprocess symbol(s)
```


