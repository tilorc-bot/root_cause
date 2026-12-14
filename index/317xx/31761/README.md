# 31761: `subs()` incorrectly simplifies an unrelated square root, changing the value of an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31761](https://github.com/sympy/sympy/issues/31761) |
| **State** | open |
| **Labels** | `Wrong Result`, `core.subs` |
| **Opened** | 2026-12-13 |
| **Updated** | 2026-12-13 |

## Body


```python
from sympy import symbols, sqrt

x, y, z = symbols('x y z')

>>> (x*y*sqrt(z**2)).subs(x*y, 1)
z
```

The expected result is `sqrt(z**2)`.

This is a mathematical error. For example, taking `z = -2` gives

```python
>>> (x*y*sqrt(z**2)).subs(x*y, 1).subs(z, -2)
-2
```

The correct answer is `2`. The substitution doesn't even involve `z`.


### Cause

In [`Mul._eval_subs`](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/core/mul.py#L1749-L1778), `breakup()` represents `sqrt(z**2)` as the base `z**2` with exponent `1/2`.

When reconstructing the unmatched factors, `rejoin()` does the following:

```python
(b, e) = base_exp(b)
return Pow(b, e*co)
```

This extracts the inner exponent `2` and multiplies it by `1/2`, producing `z`.

In general, `(a**b)**c` cannot be replaced by `a**(b*c)`.

### Suggested fix

Keep the original commutative factors during `breakup()` and use them directly when reconstructing unmatched factors. This avoids unnecessarily decomposing and reconstructing their powers while still allowing substitutions inside them.

```diff
diff --git a/sympy/core/mul.py b/sympy/core/mul.py
index fd5f127..73deb3d 100644
--- a/sympy/core/mul.py
+++ b/sympy/core/mul.py
@@ -1746,7 +1746,7 @@ def base_exp(a):
                 return a.as_base_exp()
             return a, S.One
 
-        def breakup(eq):
+        def breakup(eq, originals=None):
             """break up powers of eq when treated as a Mul:
                    b**(Rational*e) -> b**e, Rational
                 commutatives come back as a dictionary {b**e: Rational}
@@ -1754,8 +1754,8 @@ def breakup(eq):
             """
 
             (c, nc) = (defaultdict(int), [])
-            for a in Mul.make_args(eq):
-                a = powdenest(a)
+            for factor in Mul.make_args(eq):
+                a = powdenest(factor)
                 (b, e) = base_exp(a)
                 if e is not S.One:
                     (co, _) = e.as_coeff_mul()
@@ -1763,6 +1763,8 @@ def breakup(eq):
                     e = co
                 if a.is_commutative:
                     c[b] += e
+                    if originals is not None:
+                        originals[b].append(factor)
                 else:
                     nc.append([b, e])
             return (c, nc)
@@ -1817,7 +1819,8 @@ def ndiv(a, b):
 
         # break self and old into factors
 
-        (c, nc) = breakup(self2)
+        originals = defaultdict(list)
+        (c, nc) = breakup(self2, originals)
         (old_c, old_nc) = breakup(old)
 
         # update the coefficients if we had an extraction
@@ -1972,7 +1975,8 @@ def ndiv(a, b):
                 e = c[b] - old_c[b]*do
                 margs.append(rejoin(b, e))
             else:
-                margs.append(rejoin(b.subs(old, new), c[b]))
+                # Rejoining can incorrectly denest an unrelated power.
+                margs.extend(f.subs(old, new) for f in originals[b])
         if cdid and not ncdid:
 
             # in case we are replacing commutative with non-commutative,
```

### Regression tests

I would add the following to `sympy/core/tests/test_subs.py`.

```python
def test_mul_subs_preserves_unmatched_powers():
    assert (x*y*sqrt(z**2)).subs(x*y, 1) == sqrt(z**2)
    assert (x*y*sqrt((x*y + z)**2)).subs(x*y, 1) == sqrt((1 + z)**2)
    assert (x*y*z**(a/2)).subs(x*y, 1) == z**(a/2)
```

The second assertion also checks that substitutions inside an unmatched factor still work.


