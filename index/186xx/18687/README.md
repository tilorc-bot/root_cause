# 18687: RisingFactorial and FallingFactorial corner cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18687](https://github.com/sympy/sympy/issues/18687) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2020-02-19 |
| **Updated** | 2020-02-23 |

## Body

I used code like the following to test some corner cases of rising and falling factorials
```python
>>> for i in cartes((-oo,oo),repeat=2):
...  rf(*i),rf(*i).rewrite(gamma)
...
```
Here are results where there was a discrepancy bewteen the two and it might be worth recognizing those cases in the `eval` method of `rf` and `ff` by returning an evaluated form rather than the unevaluated form:
```python
(RisingFactorial(-oo, -oo), 1)
(RisingFactorial(-oo, oo), nan)
(RisingFactorial(oo, -oo), nan)
(RisingFactorial(oo, oo), nan)
(RisingFactorial(3, oo), oo)
(RisingFactorial(oo, oo), nan)
(RisingFactorial(-oo, -oo), 1)
(RisingFactorial(oo, oo), nan)
(RisingFactorial(-oo, -oo), 1)
```
For the following case,
```
(RisingFactorial(3, -oo), gamma(-oo)/2)
```
it seems like `zoo` or nan would be appropriate for
`rf(3, -oo)`: 
```python
>>> rf(x,-3)
1/((x - 3)*(x - 2)*(x - 1))
```
If `x` is positive and the `-3` is replaced with `-oo` then 
the product in the denominator will be `(x - 1)*...*0*...-oo`.
(I don't know how to reason about whether or not the eventual
`-oo` should be considered.)

Here is a diff that adds a few tweaks and localizes the `x,k` are `Number,Number` case into `ff` but does not address the corner cases:
```diff
diff --git a/sympy/functions/combinatorial/factorials.py b/sympy/functions/combinatorial/factorials.py
index 7f58a28..7a56c76 100644
--- a/sympy/functions/combinatorial/factorials.py
+++ b/sympy/functions/combinatorial/factorials.py
@@ -559,50 +559,38 @@ def eval(cls, x, k):
         elif x is S.One:
             return factorial(k)
         elif k.is_Integer:
-            if k.is_zero:
+            if k is S.Zero:
                 return S.One
-            else:
-                if k.is_positive:
-                    if x is S.Infinity:
-                        return S.Infinity
-                    elif x is S.NegativeInfinity:
-                        if k.is_odd:
-                            return S.NegativeInfinity
-                        else:
-                            return S.Infinity
+            if x.is_Number:
+                return FallingFactorial(x + k - 1, k)
+            if k.is_positive:
+                if isinstance(x, Poly):
+                    gens = x.gens
+                    if len(gens)!= 1:
+                        raise ValueError("rf only defined for "
+                                    "polynomials on one generator")
                     else:
-                        if isinstance(x, Poly):
-                            gens = x.gens
-                            if len(gens)!= 1:
-                                raise ValueError("rf only defined for "
-                                            "polynomials on one generator")
-                            else:
-                                return reduce(lambda r, i:
-                                              r*(x.shift(i)),
-                                              range(0, int(k)), 1)
-                        else:
-                            return reduce(lambda r, i: r*(x + i),
-                                        range(0, int(k)), 1)
-
+                        return reduce(lambda r, i:
+                                      r*(x.shift(i)),
+                                      range(0, int(k)), 1)
                 else:
-                    if x is S.Infinity:
-                        return S.Infinity
-                    elif x is S.NegativeInfinity:
-                        return S.Infinity
+                    return reduce(lambda r, i: r*(x + i),
+                                range(0, int(k)), 1)
+
+            else:
+                if isinstance(x, Poly):
+                    gens = x.gens
+                    if len(gens)!= 1:
+                        raise ValueError("rf only defined for "
+                                    "polynomials on one generator")
                     else:
-                        if isinstance(x, Poly):
-                            gens = x.gens
-                            if len(gens)!= 1:
-                                raise ValueError("rf only defined for "
-                                            "polynomials on one generator")
-                            else:
-                                return 1/reduce(lambda r, i:
-                                                r*(x.shift(-i)),
-                                                range(1, abs(int(k)) + 1), 1)
-                        else:
-                            return 1/reduce(lambda r, i:
-                                            r*(x - i),
-                                            range(1, abs(int(k)) + 1), 1)
+                        return 1/reduce(lambda r, i:
+                                        r*(x.shift(-i)),
+                                        range(1, abs(int(k)) + 1), 1)
+                else:
+                    return 1/reduce(lambda r, i:
+                                    r*(x - i),
+                                    range(1, abs(int(k)) + 1), 1)
 
         if k.is_integer == False:
             if x.is_integer and x.is_negative:
@@ -698,7 +686,7 @@ def eval(cls, x, k):
         elif k.is_integer and x == k:
             return factorial(x)
         elif k.is_Integer:
-            if k.is_zero:
+            if k is S.Zero:
                 return S.One
             else:
                 if k.is_positive:
@@ -720,8 +708,12 @@ def eval(cls, x, k):
                                               r*(x.shift(-i)),
                                               range(0, int(k)), 1)
                         else:
-                            return reduce(lambda r, i: r*(x - i),
-                                          range(0, int(k)), 1)
+                            if x.is_Integer:
+                                if k > x:
+                                    return S.Zero
+                                x = int(x)
+                            return sympify(reduce(lambda r, i: r*(x - i),
+                                          range(0, int(k)), 1))
                 else:
                     if x is S.Infinity:
                         return S.Infinity
```

There is also a discrepancy between the evaluated expression below when expressed as `gamma`; the `zoo` matches wolframalpha:
```python
>>> ff(-2,1.1).n()
oo
>>> ff(-2,1.1).rewrite(gamma)
zoo
```
