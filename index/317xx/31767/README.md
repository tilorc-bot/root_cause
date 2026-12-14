# 31767: `diff(fps(a*exp(x), x), a)` gives incorrect coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31767](https://github.com/sympy/sympy/issues/31767) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-14 |
| **Updated** | 2026-12-14 |

## Body

### 

```python
from sympy import symbols, exp, fps, diff

x, a = symbols('x a')
f = fps(a*exp(x), x)

>>> f.truncate(4)
a + a*x + a*x**2/2 + a*x**3/6 + O(x**4)

>>> diff(f, a).truncate(4)
1 + a + a*x + a*x**2/2 + a*x**3/6 + O(x**4)
```

The expected result is

```python
1 + x + x**2/2 + x**3/6 + O(x**4)
```

Since $\frac{\partial}{\partial a}(ae^x)=e^x$, the result should be independent of `a`.

The error is apparent even from the constant coefficient:

```python
>>> f[0]
a
>>> diff(f, a)[0]
a + 1
>>> diff(f[0], a)
1
```

Interestingly, the differentiated object has the correct underlying function:

```python
>>> diff(f, a).function
exp(x)
```


### Cause

[`FormalPowerSeries._eval_derivative`](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/series/formal.py#L1143-L1164) applies the coefficient-shifting rule for differentiation with respect to the expansion variable regardless of which variable is being differentiated.

Differentiation with respect to a parameter should instead differentiate the coefficients at fixed indices.

An additional complication is that parameter-dependent prefactors can be stored in either `ak` or `xk`. In this example:

```python
>>> f.xk.formula
a*x**_k
>>> f.ind
a
```

Differentiating `ak` alone would therefore also give an incorrect result.

### Suggested fix

Handle parameter differentiation separately, extracting any parameter-dependent prefactor from `xk` and differentiating its product with the coefficient formula.

This avoids recomputing the entire series and preserves the existing algorithm for differentiation with respect to the expansion variable.

<details>
<summary>Proposed patch</summary>

```diff
diff --git a/sympy/series/formal.py b/sympy/series/formal.py
index ce4bbb6..fdd08fa 100644
--- a/sympy/series/formal.py
+++ b/sympy/series/formal.py
@@ -965,6 +965,11 @@ def eval(cls, p, x, n):
         if p.is_polynomial(x) and n.is_integer:
             return p.coeff(x, n)
 
+    def _eval_derivative(self, s):
+        p, x, n = self.args
+        if not x.has(s) and not n.has(s):
+            return Coeff(p.diff(s), x, n)
+
 
 class FormalPowerSeries(SeriesBase):
     """
@@ -1143,6 +1148,18 @@ def _eval_as_leading_term(self, x, logx, cdir):
     def _eval_derivative(self, x):
         f = self.function.diff(x)
         ind = self.ind.diff(x)
+        if x != self.x:
+            if not f.has(self.x):
+                return f
+            # Differentiate coefficients at fixed index. A parameter-dependent
+            # prefactor can be stored in either sequence.
+            powers, scale = self.xk.formula.as_independent(x, as_Add=False)
+            if scale.has(self.x, *self.xk.variables):
+                # The parameter changes the basis itself.
+                return None
+            ak = sequence((self.ak.formula * scale).diff(x), self.ak.args[1])
+            xk = sequence(powers, self.xk.args[1])
+            return self.func(f, self.x, self.x0, self.dir, (ak, xk, ind))
 
         pow_xk = self._get_pow_x(self.xk.formula)
         ak = self.ak
```

The change to `Coeff` handles polynomial coefficients. When the parameter changes the basis itself, as in `x**a`, the patch conservatively leaves the derivative unevaluated.

</details>

<details>
<summary>Regression tests</summary>

In `sympy/series/tests/test_formal.py`:

```python
def test_fps_parameter_derivative():
    s = fps(y*exp(x), x)
    assert s.diff(y).truncate(4) == 1 + x + x**2/2 + x**3/6 + O(x**4)
    assert s.diff(y, 2) == 0
    assert fps(y*x**2, x).diff(y).polynomial(4) == x**2
    assert fps(y + exp(x), x).diff(y) == 1
    assert (s*y).diff(y).polynomial(3) == 2*y + 2*x*y + x**2*y

    mixed = fps(exp(x))*y**2 + fps(cos(x))*y
    assert mixed.diff(y).polynomial(3).expand() == 2*y + 1 + 2*x*y + x**2*y - x**2/2

    t = fps(x**y*exp(x), x)
    assert t.diff(y) == Derivative(t, y)
```

</details>



This is separate from the series construction problems described in P4 and P6 of #31282. In the example here, the original series is correct and the error is introduced during differentiation.
