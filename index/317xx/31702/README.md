# 31702: solve misses the positive root of a nested square-root equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31702](https://github.com/sympy/sympy/issues/31702) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-11 |
| **Updated** | 2026-12-11 |

## Body

## Reproducer

```python
from sympy import solve, sqrt, symbols

x = symbols("x", real=True)
u = x**2 + 7
g = sqrt(u) + sqrt(sqrt(u))

print(solve(g - 6, x))
```

This returns `[-3]`. The expected result is `[-3, 3]`. With `positive=True` in place of `real=True`, the same example returns `[]` and the expected result is `[3]`.

Let `p = sqrt(sqrt(u))`. Since `p` is positive, `p**2 + p - 6 = 0` gives `p = 2`, so `x**2 = 9`. Both roots satisfy the original equation using principal square roots. `check=False` still omits `3`. 

## Cause

`unrad` produces `p**2 + p - 6 = 0` together with the relation `p**4 - x**2 - 7 = 0`. Solving the relation for `x` gives both `-sqrt(p**4 - 7)` and `sqrt(p**4 - 7)`. `_solve` takes element `[0]` before substituting back, so the positive branch never reaches solution checking. 

## Proposed fix

Keep the existing handling of the first inverse branch. With checking enabled, add candidates from further branches only when the original expression passes `checksol` with numerical tolerance and forced positivity disabled. With `check=False`, keep all generated candidates.

```diff
diff --git a/sympy/solvers/solvers.py b/sympy/solvers/solvers.py
--- a/sympy/solvers/solvers.py
+++ b/sympy/solvers/solvers.py
@@ -1720,8 +1720,20 @@
                 eq, cov = u
                 if cov:
                     isym, ieq = cov
-                    inv = _vsolve(ieq, symbol, **flags)[0]
-                    rv = {inv.subs(xi) for xi in _solve(eq, isym, **flags)}
+                    inverses = _vsolve(ieq, symbol, **flags)
+                    if inverses:
+                        auxiliary_solutions = _solve(eq, isym, **flags)
+                        rv = {inverses[0].subs(xi) for xi in auxiliary_solutions}
+                        additional = {inv.subs(xi) for xi in auxiliary_solutions
+                                      for inv in inverses[1:]}
+                        rv.update(
+                            candidate for candidate in additional - rv
+                            if not check or checksol(
+                                f, symbol, candidate, numerical=False, force=False
+                            ) is True
+                        )
+                    else:
+                        rv = None
                 else:
                     try:
                         rv = set(_vsolve(eq, symbol, **flags))
```

The stricter check matters for this variation of the reproducer.

```python
d = (3 - 2*sqrt(2))**14
solve(g - 6 + d*(x + 3), x)
```

Sending both inverse branches through the default checker adds `3`, whose exact residual is `6*d > 0`. The residual is about `1.15e-10`, which is below the default tolerance. The proposed guard rejects `3`.


