# 14016: equals is missing quick exit possibility

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14016](https://github.com/sympy/sympy/issues/14016) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-01-26 |
| **Updated** | 2019-02-27 |

## Body

After an initial simplification, `Expr.equals` has the lines

```
        # they aren't the same so see if we can make the difference 0;
        # don't worry about doing simplification steps one at a time
        # because if the expression ever goes to 0 then the subsequent
        # simplification steps that are done will be very fast.
        diff = factor_terms(simplify(self - other), radical=True)

        if not diff:
            return True

        if not diff.has(Add, Mod):
            # if there is no expanding to be done after simplifying
            # then this can't be a zero
            return False
```

The `has(Add, Mod)` is intended to make sure there is no Mod and that there are no unexpanded portions of the expression, but `(x + 1).has(Add)` is True so this exit is not happening.

Since we have an `is_rational_function` method for Expr, there should probably be something like

```
diff = self - other
if diff.is_rational_function():
    diff = _mexpand(diff, recursive=True)
    # conditions on coefficients? perhaps if all powers have Integer exponents then we conclude?
diff = factor_terms(simplify(diff), radical=True)
...
```

Here is a possible direction:

```diff
diff --git a/sympy/core/expr.py b/sympy/core/expr.py
index c36d6f2..577984a 100644
--- a/sympy/core/expr.py
+++ b/sympy/core/expr.py
@@ -648,6 +648,7 @@ def equals(self, other, failing_expression=False):
         used to return True or False.

         """
+        from sympy.core.function import expand_mul
         from sympy.simplify.simplify import nsimplify, simplify
         from sympy.solvers.solveset import solveset
         from sympy.polys.polyerrors import NotAlgebraic
@@ -658,17 +659,33 @@ def equals(self, other, failing_expression=False):
             return True

         # they aren't the same so see if we can make the difference 0;
-        # don't worry about doing simplification steps one at a time
+        # don't worry (too much) about doing simplification steps one at a time
         # because if the expression ever goes to 0 then the subsequent
         # simplification steps that are done will be very fast.
-        diff = factor_terms(simplify(self - other), radical=True)
+        diff = self - other
+        if diff.is_rational_function():
+            diff = expand_mul(diff)  # watch out for large powers that we don't want to expand outright
+        else:
+            diff = simplify(self - other)
+
+        diff = factor_terms(diff, radical=True)

         if not diff:
             return True

-        if not diff.has(Add, Mod):
+        if diff.is_Mul and not diff.is_infinite:
+            rv = False
+            for m in diff.args:
+                z = m.equals(0)
+                if z is None:
+                    rv = None
+                elif z is True:
+                    return True
+            return rv
+
+        if not diff.has(Mod) and diff.is_Add and not any(a.has(Add) for a in diff.args):
             # if there is no expanding to be done after simplifying
-            # then this can't be a zero
+            # and no Mod function, then this can't be a zero
             return False

         constant = diff.is_constant(simplify=False, failing_number=True)
```

I am putting this here for ideas, not as a final diff.

And this will now pass:

```
>>> eq
-x*(sqrt(2) + sqrt(3)) + x*sqrt(2*sqrt(6) + 5)
>>> eq.equals(0)
True
>>> (x + 1).equals(0)
False
```
