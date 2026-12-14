# 19435: UnevaluatedExpr.is_commutative is None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19435](https://github.com/sympy/sympy/issues/19435) |
| **State** | open |
| **Labels** | `printing.pretty` |
| **Opened** | 2020-05-26 |
| **Updated** | 2023-01-25 |

## Body

The None value leads to less pretty printing. 
```python
>>> print(1/UnevaluatedExpr(sqrt(pi)))
(sqrt(pi))**(-1)
```

The following tweaks to str and pretty are a move to make it look better:
```python
>>> print(1/UnevaluatedExpr(sqrt(pi)))
1/sqrt(pi)
```

```diff
diff --git a/sympy/printing/pretty/pretty.py b/sympy/printing/pretty/pretty.py
index 716ab21..0712226 100644
--- a/sympy/printing/pretty/pretty.py
+++ b/sympy/printing/pretty/pretty.py
@@ -1792,7 +1792,7 @@ def _print_Mul(self, product):
 
         # Gather terms for numerator/denominator
         for item in args:
-            if item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative:
+            if item.is_commutative is not False and item.is_Pow and item.exp.is_Rational and item.exp.is_negative:
                 if item.exp != -1:
                     b.append(Pow(item.base, -item.exp, evaluate=False))
                 else:
@@ -1882,7 +1882,7 @@ def _print_nth_root(self, base, expt):
     def _print_Pow(self, power):
         from sympy.simplify.simplify import fraction
         b, e = power.as_base_exp()
-        if power.is_commutative:
+        if power.is_commutative is not False:
             if e is S.NegativeOne:
                 return prettyForm("1")/self._print(b)
             n, d = fraction(e)
diff --git a/sympy/printing/str.py b/sympy/printing/str.py
index ba62035..bd18a64 100644
--- a/sympy/printing/str.py
+++ b/sympy/printing/str.py
@@ -295,7 +295,7 @@ def _print_Mul(self, expr):
 
         # Gather args for numerator/denominator
         for item in args:
-            if item.is_commutative and item.is_Pow and item.exp.is_Rational and item.exp.is_negative:
+            if item.is_commutative is not False and item.is_Pow and item.exp.is_Rational and item.exp.is_negative:
                 if item.exp != -1:
                     b.append(Pow(item.base, -item.exp, evaluate=False))
                 else:
@@ -586,7 +586,7 @@ def _print_Pow(self, expr, rational=False):
         if expr.exp is S.Half and not rational:
             return "sqrt(%s)" % self._print(expr.base)
 
-        if expr.is_commutative:
+        if expr.is_commutative is not False:
             if -expr.exp is S.Half and not rational:
                 # Note: Don't test "expr.exp == -S.Half" here, because that will
                 # match -0.5, which we don't want.
```
