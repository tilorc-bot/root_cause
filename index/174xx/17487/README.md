# 17487: avoid 'imaginary coefficients' error when solving inequalities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17487](https://github.com/sympy/sympy/issues/17487) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2019-08-22 |
| **Updated** | 2019-08-24 |

## Body

The following diff should perhaps be considered to avoid raising the error
```
raise ValueError(filldedent('''
    %s contains imaginary parts which cannot be
    made 0 for any value of %s satisfying the
    inequality, leading to relations like I < 0.
    '''  % (expr.subs(gen, _gen), _gen)))
```
If taking `im` of `expanded_e` only wraps `expanded_e` (except for a coefficient)
then I am not sure it should be processed.
```diff
diff --git a/sympy/solvers/inequalities.py b/sympy/solvers/inequalities.py
index 75a7ac1..25dab3d 100644
--- a/sympy/solvers/inequalities.py
+++ b/sympy/solvers/inequalities.py
@@ -598,11 +598,12 @@ def valid(x):
             # If expr contains imaginary coefficients, only take real
             # values of x for which the imaginary part is 0
             make_real = S.Reals
-            if im(expanded_e) != S.Zero:
+            _, ime = im(expanded_e).as_coeff_Mul()
+            if ime != S.Zero and not isinstance(ime, im):
                 check = True
                 im_sol = FiniteSet()
                 try:
-                    a = solveset(im(expanded_e), gen, domain)
+                    a = solveset(ime, gen, domain)
                     if not isinstance(a, Interval):
                         for z in a:
                             if z not in singularities and valid(z) and z.is_extended_real:
@@ -671,7 +672,7 @@ def valid(x):
             if valid(_pt(start, end)):
                 sol_sets.append(Interval.open(start, end))
 
-            if im(expanded_e) != S.Zero and check:
+            if ime != S.Zero and check:
                 rv = (make_real).intersect(_domain)
             else:
                 rv = Intersection(
```
