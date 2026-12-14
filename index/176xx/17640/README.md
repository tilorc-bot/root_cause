# 17640: Hanging evaluation for expressions involving power towers.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17640](https://github.com/sympy/sympy/issues/17640) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-09-23 |
| **Updated** | 2019-09-23 |

## Body

I see evaluating some assumptions like `is_prime` and `is_composite` consumes extreme amount of memory, and the computation hangs for large power towers.
```python3
from sympy import *

expr = Pow(3, 3, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr.is_prime
```

One problem is that the assumption handler tries to evaluate things numerically.
I have some draft fix as below, although it is not the best fix now, but I think that that the handler can be improved to compute the inequality `self.exp > 1` without any aggressive usage of numerical evaluation.

```diff
$ git diff
diff --git a/sympy/core/power.py b/sympy/core/power.py
index 4a0d08c0a6..ee9d8ae42c 100644
--- a/sympy/core/power.py
+++ b/sympy/core/power.py
@@ -667,16 +667,18 @@ def _eval_is_prime(self):
         '''
         An integer raised to the n(>=2)-th power cannot be a prime.
         '''
-        if self.base.is_integer and self.exp.is_integer and (self.exp - 1).is_positive:
+        base, exp = self.base, self.exp
+        if base.is_integer and exp.is_Integer and (exp - 1).is_positive:
             return False

     def _eval_is_composite(self):
         """
         A power is composite if both base and exponent are greater than 1
         """
-        if (self.base.is_integer and self.exp.is_integer and
-            ((self.base - 1).is_positive and (self.exp - 1).is_positive or
-            (self.base + 1).is_negative and self.exp.is_positive and self.exp.is_even)):
+        base, exp = self.base, self.exp
+        if (base.is_Integer and exp.is_Integer and
+            ((base - 1).is_positive and (exp - 1).is_positive or
+            (base + 1).is_negative and exp.is_positive and exp.is_even)):
             return True

     def _eval_is_polar(self):
```

I think that there are some other problems with the addition as well
For example
```python3
from sympy import *

expr = Pow(3, 3, evaluate=False)
expr = Pow(3, expr, evaluate=False)
expr = Pow(3, expr, evaluate=False)

expr + 1
```
It does not tries to compute the power, ![image](https://user-images.githubusercontent.com/34944973/65400825-660c6c80-ddff-11e9-85b0-f520204e7ad7.png)
but when another nested power is added in the above statement, it uses a lot of CPU and the evaluation hangs, though it should be done via returning an unevaluated addition object.
