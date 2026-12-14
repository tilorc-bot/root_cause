# 31760: `integrate` returns a negative value for a positive integrand

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31760](https://github.com/sympy/sympy/issues/31760) |
| **State** | open |
| **Labels** | `Likely duplicate` |
| **Opened** | 2026-12-13 |
| **Updated** | 2026-12-14 |

## Body


```python
from sympy import S, atan, exp, integrate, symbols

x, a = symbols('x a', real=True)
f = exp(-1/x**2)/x**2
print(integrate(f, (x, -1, 1)))   # -sqrt(pi)*erf(1)
```

This gives about $-1.493648$. By symmetry and the substitution $u=1/x$ on the positive half,

```math
\int_{-1}^1 \frac{e^{-1/x^2}}{x^2}\,dx = 2\int_1^\infty e^{-u^2}\,du = \sqrt{\pi}\,\mathrm{erfc}(1) \approx 0.278806.
```

Splitting the integral at zero gives the correct result.

### Why it happens

The antiderivative $F(x)=-\sqrt{\pi}\mathrm{erf}(1/x)/2$ has a jump at zero. The missing term is $F(0^-)-F(0^+)=\sqrt{\pi}$.

[`Expr._eval_interval`](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/core/expr.py#L1047-L1065) already corrects for jumps at detected singularities. Here the pole lies inside `erf`, so the denominator check misses it.

### Proposed fix

For fixed poles and bounds, include isolated poles in rational arguments of `erf`, `erfc`, `Si`, `tanh` and `atan` in the existing singularity check. Take one-sided limits of the **whole primitive** at each distinct point. Several terms can jump at the same point, and their jumps can also cancel.

For example, before this patch `atan(1/x)._eval_interval(x, -S.One, S.One)` gives $\pi/2$ instead of $-\pi/2$. This example concerns `_eval_interval` directly. Integrating the derivative with `integrate` already gives the correct value.

#### Moving poles

```python
g = f.subs(x, x-a)
result = integrate(g, (x, -1, 1))
print(result.subs(a, 0))   # should agree with splitting f at zero
```

The pole can move through either endpoint, so testing for an interior pole before substitution is insufficient. For terms $cH(1/p(x))$ with $c$ independent of $x$, a real polynomial $p$ and finite real bounds, we can use a continuous primitive. Write $H(\pm\infty)=m\pm h$. Replace $H(1/p)$ by

```math
H(1/p)-h\,\mathrm{sign}(p)\quad(p\ne 0),\qquad m\quad(p=0).
```

This only changes the integration constant on each interval between zeros of $p$. Both one-sided limits now equal $m$, including at repeated roots. The five functions use the following values.

| $H$ | $m$ | $h$ |
| --- | ---: | ---: |
| `erf` | $0$ | $1$ |
| `erfc` | $1$ | $-1$ |
| `Si` | $0$ | $\pi/2$ |
| `tanh` | $0$ | $1$ |
| `atan` | $0$ | $\pi/2$ |

For a moving pole, the correction is applied term by term. In particular, the two terms in `erf(1/(x-a)) + tanh(1/(x-a))` each contribute a correction of $-2$ when $a=0$ on $[-1,1]$. Correcting just the `erf` term misses the second jump. The `tanh` case can also be reproduced with `integrate` alone.

```python
from sympy import tanh

F = tanh(1/(x-a))
value = integrate(F.diff(x), (x, -1, 1))
print(value.subs(a, 0))  # expected 2*tanh(1) - 2
```

#### Why the real assumption matters

The symbolic correction requires SymPy to establish that $p$ is real on the real axis. In particular, declaring `a` real **before integration** matters here. With an unconstrained symbol, substituting zero after integration still gives the wrong result.

```python
z = symbols('z')
result = integrate(f.subs(x, x-z), (x, -1, 1))
print(result.subs(z, 0))  # still -sqrt(pi)*erf(1)
```

For nonreal $z$, the pole at $x=z$ is off the integration path. Simply dropping the realness check would be incorrect because `sign(x-z)` can vary continuously with real $x$. For this particular shift, one possible extension is to use the corrected formula when `Eq(im(z), 0)` holds and the ordinary endpoint difference otherwise.

<details>
<summary>Proposed patch and regression tests against 0e56a08</summary>

All five new tests passed locally. Across `test_expr.py`, `test_integrals.py`, `test_error_functions.py` and `test_piecewise.py`, the run had 430 passes, two expected failures and 18 deselected tests.

```diff
diff --git a/sympy/core/expr.py b/sympy/core/expr.py
--- a/sympy/core/expr.py
+++ b/sympy/core/expr.py
@@ -999,6 +999,10 @@
         """
         from sympy.calculus.accumulationbounds import AccumBounds
         from sympy.functions.elementary.exponential import log
+        from sympy.functions.elementary.hyperbolic import tanh
+        from sympy.functions.elementary.trigonometric import atan
+        from sympy.functions.special.error_functions import (
+            erf, erfc, Si, _eval_reciprocal_interval)
         from sympy.series.limits import limit, Limit
         from sympy.sets.sets import Interval
         from sympy.solvers.solveset import solveset
@@ -1026,6 +1030,14 @@
         if a == b:
             return S.Zero
 
+        terms = self.atoms(log, erf, erfc, Si, tanh, atan)
+        if (a is not None and b is not None and a.is_real and b.is_real
+                and any(t.func is not log for t in terms)):
+            # A moving pole can coincide with either endpoint after substitution.
+            result = _eval_reciprocal_interval(self, x, a, b)
+            if result is not None:
+                return result
+
         A = _eval_endpoint(left=True)
         if A is S.NaN:
             return A
@@ -1046,9 +1058,18 @@
             # if singularities is a ConditionSet (not iterable), catch the exception and pass
             singularities = solveset(self.cancel().as_numer_denom()[1], x,
                 domain=domain)
-            for logterm in self.atoms(log):
-                singularities = singularities | solveset(logterm.args[0], x,
-                    domain=domain)
+            for term in terms:
+                arg = term.args[0]
+                if isinstance(term, log):
+                    singularities |= solveset(arg, x, domain=domain)
+                elif arg.is_rational_function(x):
+                    # A pole in an argument can give the primitive
+                    # a finite jump even when its own denominator is constant.
+                    den = arg.as_numer_denom()[1]
+                    if den.has(x):
+                        poles = solveset(den, x, domain=domain)
+                        if poles.is_FiniteSet:
+                            singularities |= poles
             try:
                 for s in singularities:
                     if value is S.NaN:
diff --git a/sympy/core/tests/test_expr.py b/sympy/core/tests/test_expr.py
--- a/sympy/core/tests/test_expr.py
+++ b/sympy/core/tests/test_expr.py
@@ -23,10 +23,10 @@
 from sympy.functions.elementary.hyperbolic import sinh, tanh
 from sympy.functions.elementary.miscellaneous import sqrt, Max
 from sympy.functions.elementary.piecewise import Piecewise
-from sympy.functions.elementary.trigonometric import tan, sin, cos
+from sympy.functions.elementary.trigonometric import atan, tan, sin, cos
 from sympy.functions.special.delta_functions import (Heaviside,
     DiracDelta)
-from sympy.functions.special.error_functions import Si
+from sympy.functions.special.error_functions import erf, erfc, Si
 from sympy.functions.special.gamma_functions import gamma
 from sympy.functions.special.zeta_functions import zeta
 from sympy.integrals.integrals import integrate, Integral
@@ -1904,6 +1904,33 @@
     assert Si(1/x)._eval_interval(x, S.Zero, S.One) == -pi/2 + Si(1)
 
 
+def test_eval_interval_reciprocal():
+    a = Symbol('a', real=True)
+    value = erfc(1/(x-a))._eval_interval(x, -S.One, S.One)
+    assert value.subs(a, 0) == 2*erfc(1)
+    assert value.subs(a, 1) == erfc(S.Half)
+    moving_bound = Si(1/x)._eval_interval(x, S.Zero, a)
+    assert moving_bound.subs(a, 0) == 0
+    assert moving_bound.subs(a, -1) == pi/2 - Si(1)
+    assert erf(1/x**2)._eval_interval(x, -S.One, S.One) == 0
+    assert (erf(1/x)**2)._eval_interval(x, -S.One, S.One) == 0
+    assert erf((x+1)/x)._eval_interval(x, -S.One, S.One) == erf(2) - 2
+    mixed = erf(1/x) + tanh(1/x)
+    assert mixed._eval_interval(x, -S.One, S.One) == 2*erf(1) + 2*tanh(1) - 4
+
+
+def test_eval_interval_tanh_atan_reciprocal():
+    a = Symbol('a', real=True)
+    for func, expected in [(tanh, 2*tanh(1) - 2), (atan, -pi/2)]:
+        assert func(1/x)._eval_interval(x, -S.One, S.One) == expected
+        value = func(1/(x-a))._eval_interval(x, -S.One, S.One)
+        assert value.subs(a, 0) == expected
+        assert value.subs(a, 1) == func(S.Half) - func(oo)
+    mixed = erf(1/(x-a)) + tanh(1/(x-a))
+    result = mixed._eval_interval(x, -S.One, S.One)
+    assert result.subs(a, 0) == 2*erf(1) + 2*tanh(1) - 4
+
+
 def test_primitive():
     assert (3*(x + 1)**2).primitive() == (3, (x + 1)**2)
     assert (6*x + 2).primitive() == (2, 3*x + 1)
diff --git a/sympy/functions/special/error_functions.py b/sympy/functions/special/error_functions.py
--- a/sympy/functions/special/error_functions.py
+++ b/sympy/functions/special/error_functions.py
@@ -9,20 +9,56 @@
 from sympy.core.function import DefinedFunction, ArgumentIndexError, expand_mul
 from sympy.core.logic import fuzzy_or
 from sympy.core.numbers import I, pi, Rational, Integer
-from sympy.core.relational import is_eq
+from sympy.core.relational import Eq, is_eq
 from sympy.core.power import Pow
 from sympy.core.singleton import S
 from sympy.core.symbol import Dummy, uniquely_named_symbol
 from sympy.core.sympify import sympify
 from sympy.functions.combinatorial.factorials import factorial, factorial2, RisingFactorial
-from sympy.functions.elementary.complexes import  polar_lift, re, unpolarify
+from sympy.functions.elementary.complexes import polar_lift, re, sign, unpolarify
 from sympy.functions.elementary.integers import ceiling, floor
 from sympy.functions.elementary.miscellaneous import sqrt, root
 from sympy.functions.elementary.exponential import exp, log, exp_polar
-from sympy.functions.elementary.hyperbolic import cosh, sinh
+from sympy.functions.elementary.hyperbolic import cosh, sinh, tanh
+from sympy.functions.elementary.piecewise import Piecewise
 from sympy.functions.elementary.trigonometric import cos, sin, sinc, atan
 from sympy.functions.special.hyper import hyper, meijerg
 from sympy.external.mpmath import prec_to_dps, local_workprec
+
+
+def _eval_reciprocal_interval(expr, x, a, b):
+    """Evaluate c*F(1/p(x)) when the zeros of p can cross the endpoints."""
+    # The limits of F at +/-oo are centre +/- height. Subtracting
+    # height*sign(p) changes only the integration constant between zeros
+    # of the real polynomial p. At every zero the new limit is centre.
+    limits = {erf: (0, 1), erfc: (1, -1), Si: (0, pi/2),
+              tanh: (0, 1), atan: (0, pi/2)}
+
+    def endpoint(func, t):
+        centre, height = limits[func]
+        if t.is_zero:
+            return S(centre)
+        return Piecewise((centre, Eq(t, 0)), (func(1/t) - height*sign(t), True))
+
+    rest = []
+    values = []
+    for term in Add.make_args(expr):
+        c, f = term.as_independent(x, as_Add=False)
+        if f.func in limits:
+            p = 1/f.args[0]
+            # For fixed poles and bounds use the one-sided limits of the
+            # whole expression, including any other jumps at the same point.
+            moving = a.free_symbols or b.free_symbols or p.free_symbols - {x}
+            if (moving and p.is_polynomial(x)
+                    and p.xreplace({x: Dummy(real=True)}).is_real):
+                delta = endpoint(f.func, p.subs(x, b)) - endpoint(f.func, p.subs(x, a))
+                values.append(c*delta)
+                continue
+        rest.append(term)
+    if values:
+        return Add(*values) + Add(*rest)._eval_interval(x, a, b)
+    return None
+
 
 # TODO series expansions
 # TODO see the "Note:" in Ei
diff --git a/sympy/integrals/tests/test_integrals.py b/sympy/integrals/tests/test_integrals.py
--- a/sympy/integrals/tests/test_integrals.py
+++ b/sympy/integrals/tests/test_integrals.py
@@ -106,6 +106,36 @@
     assert integrate(log(x), (x, 0, 1)) == -1
     assert integrate(x**(-2), (x, 1, oo)) == 1
     assert integrate(1/(1 + exp(x)), (x, 0, oo)) == log(2)
+
+
+def test_integrate_erf_reciprocal():
+    f = exp(-1/x**2)/x**2
+    expected = sqrt(pi) - sqrt(pi)*erf(1)
+    assert integrate(f, (x, -1, 1)) == expected
+    assert integrate(f, (x, 1, -1)) == -expected
+    assert integrate(f, (x, -1, 0)) == expected/2
+    assert integrate(f, (x, 0, 1)) == expected/2
+    assert integrate(sin(1/x)/x, (x, -1, 1)) == pi - 2*Si(1)
+
+
+def test_integrate_erf_moving_pole():
+    t = Symbol('t', real=True)
+    f = exp(-1/(x-t)**2)/(x-t)**2
+    result = integrate(f, (x, -1, 1))
+    assert result.subs(t, 0).expand() == sqrt(pi) - sqrt(pi)*erf(1)
+    inside = sqrt(pi)*(2 - erf(2) - erf(S(2)/3))/2
+    assert (result.subs(t, S.Half) - inside).expand() == 0
+    endpoint = sqrt(pi)*(1 - erf(S.Half))/2
+    outside = sqrt(pi)*(erf(1) - erf(S.One/3))/2
+    for direction in (-1, 1):
+        assert (result.subs(t, direction) - endpoint).expand() == 0
+        assert (result.subs(t, 2*direction) - outside).expand() == 0
+
+
+def test_integrate_tanh_moving_pole():
+    a = Symbol('a', real=True)
+    f = tanh(1/(x-a)).diff(x)
+    assert integrate(f, (x, -1, 1)).subs(a, 0) == 2*tanh(1) - 2
 
 
 def test_constructor():
```

</details>

### Scope and future work

The moving-pole correction covers additive terms of the form above. It does not in general handle nested compositions or jumps from other functions at a symbolic pole.

A more general approach for fixed bounds would be to find candidate poles in rational arguments throughout the primitive, independently of the outer function. At each distinct candidate, compare the two one-sided limits of the whole primitive. Equal finite limits need no correction. For an interior point with unequal finite limits, add the left limit minus the right limit for increasing bounds. Divergent or undecidable limits need separate handling. For moving poles this would also require tracking when a pole crosses an endpoint or coincides with another pole.

*The patch and regression tests were developed with Codex assistance.*
