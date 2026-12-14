# 23548: Infinite recursion rewriting bessel functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23548](https://github.com/sympy/sympy/issues/23548) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-05-27 |
| **Updated** | 2022-05-27 |

## Body

This rewrite fails with RecursionError:
```python
In [2]: besseli(1, 2).rewrite(bessely)
---------------------------------------------------------------------------
RecursionError
```
The problem is the logic here:
https://github.com/sympy/sympy/blob/109ea4017bfdd2819916c881eadb0cfbc072efa9/sympy/functions/special/bessel.py#L481-L484
If the first rewrite just evaluates back to the same expression then the second rewrite leads to infinite recursion.

It's also possible that one rewrite succeeds but the other doesn't meaning we end up with the intermediate result:
```python
In [4]: besseli(x, y).rewrite(bessely)
Out[4]: 
 -ⅈ⋅π⋅x         ⎛      ⅈ⋅π⎞
 ───────        ⎜      ───⎟
    2           ⎜       2 ⎟
ℯ       ⋅besselj⎝x, y⋅ℯ   ⎠

```

This seems to fix it by inlining what the two separate rewrites would do:
```diff
diff --git a/sympy/functions/special/bessel.py b/sympy/functions/special/bessel.py
index 3d0df1e..c770c29 100644
--- a/sympy/functions/special/bessel.py
+++ b/sympy/functions/special/bessel.py
@@ -479,9 +479,10 @@ def _eval_rewrite_as_besselj(self, nu, z, **kwargs):
         return exp(-I*pi*nu/2)*besselj(nu, polar_lift(I)*z)
 
     def _eval_rewrite_as_bessely(self, nu, z, **kwargs):
-        aj = self._eval_rewrite_as_besselj(*self.args)
-        if aj:
-            return aj.rewrite(bessely)
+        if nu.is_integer is False:
+            return (-cot(pi*nu)*bessely(nu, z*polar_lift(I))
+                    +csc(pi*nu)*bessely(-nu, z*polar_lift(I))
+                    )*exp(-I*pi*nu/2)
 
     def _eval_rewrite_as_jn(self, nu, z, **kwargs):
         return self._eval_rewrite_as_besselj(*self.args).rewrite(jn)
```
Probably other classes in the same file have similar problems because they use similar double rewrite logic.
