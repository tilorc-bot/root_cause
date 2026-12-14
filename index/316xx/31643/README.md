# 31643: minimal_polynomial: NotAlgebraic for sec/csc/cot, and slow on trig sums at a common level

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31643](https://github.com/sympy/sympy/issues/31643) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-09 |
| **Updated** | 2026-12-11 |

## Body

`minimal_polynomial` handles `sin`, `cos` and `tan` at rational multiples of π, but not their reciprocals:

```python
>>> from sympy import minimal_polynomial, sec, csc, cot, tan, pi, Symbol
>>> x = Symbol('x')
>>> minimal_polynomial(tan(pi/7), x)
x**6 - 21*x**4 + 35*x**2 - 7
>>> minimal_polynomial(sec(pi/7), x)
NotAlgebraic: sec(pi/7) does not seem to be an algebraic element
```

The same holds for `csc` and `cot`, on 1.14.0 and on master (1.16.0.dev335+g4cecfa416). Rewriting them as `1/cos`, `1/sin` and `cos/sin` works, so a handler could do that rewrite.

Once rewritten, zero tests of short sums at a common denominator are slow. On SymPy 1.14.0, Apple M5:

```python
from sympy import minimal_polynomial, sin, tan, cos, pi, sqrt, Symbol
x = Symbol('x')
d = tan(9*pi/70) - 4*sin(16*pi/70) + 4*sin(24*pi/70) - 4*sin(32*pi/70) + sqrt(7)
minimal_polynomial(d, x)   # returns x after 746 s
```

| expression (all equal to 0) | `minimal_polynomial` |
|---|---|
| `1/cos(23π/66) + 4 sin(12π/66) − 4 sin(16π/66) + √3 − √11` | 209 s |
| `tan(π/66) − 4 sin(2π/66) + 4 sin(8π/66) + 4 sin(12π/66) − √11` | 273 s |
| `tan(7π/66) + 4 sin(4π/66) − 4 sin(20π/66) + 4 sin(28π/66) − √3` | 244 s |
| `tan(9π/70) − 4 sin(16π/70) + 4 sin(24π/70) − 4 sin(32π/70) + √7` | 746 s |
| `sin(5π/84)/sin(20π/84) + 2 sin(5π/84) − 2 sin(15π/84) + 2 sin(31π/84) − √2` | over 1200 s |

Master is no faster: the first takes 223 s there. `compose=False` raises `NotAlgebraic` on all five.

When every trig atom is at a multiple of π/n, the whole expression lies in Q(ζ_N) with N = lcm(8, 4n), times any prime under a square root that does not already divide it. Writing sin and cos through ζ_N and reducing modulo the cyclotomic polynomial Φ_N decides all five in 0.1 s with python-flint, interpreter startup included, and a control with one sign flipped comes out nonzero. A path like that, picked when all atoms share a denominator, would be much faster than composing resultants term by term. It may fit with #14494 (choosing the minpoly method by domain).

<details><summary>The python-flint check</summary>

```python
from math import lcm
from flint import fmpq_poly, fmpz_poly

def field(n):
    N = lcm(8, 4 * n)
    phi = fmpq_poly(fmpz_poly.cyclotomic(N).coeffs())
    def zeta(k):                       # z^k mod Phi_N
        c = [0] * (k % N + 1); c[k % N] = 1
        return fmpq_poly(c) % phi
    def inv(a):
        g, s, t = a.xgcd(phi)
        assert g.degree() == 0
        return (s / g[0]) % phi
    i = zeta(N // 4)
    def e(m):                          # e^(i pi m/n)
        return zeta(m * N // (2 * n))
    def sin(m): return ((e(m) - e(-m)) * inv(2 * i)) % phi
    def cos(m): return ((e(m) + e(-m)) / 2) % phi
    def sqrt(q):                       # Gauss sum, q prime ≡ 3 (mod 4) or q = 2
        if q == 2:
            return (zeta(N // 8) + zeta(-N // 8)) % phi
        g = sum(((pow(a, (q - 1) // 2, q) + 1) % q - 1) * zeta(a * N // q) for a in range(1, q))
        return (-i * g) % phi          # g = i sqrt(q)
    return phi, inv, sin, cos, sqrt

checks = []
phi, inv, sin, cos, sqrt = field(66)
checks.append((phi, "1/cos(23π/66) + 4 sin(12π/66) − 4 sin(16π/66) + √3 − √11",
               inv(cos(23)) + 4 * sin(12) - 4 * sin(16) + sqrt(3) - sqrt(11)))
tan = lambda m: sin(m) * inv(cos(m))
checks.append((phi, "tan(π/66) − 4 sin(2π/66) + 4 sin(8π/66) + 4 sin(12π/66) − √11",
               tan(1) - 4 * sin(2) + 4 * sin(8) + 4 * sin(12) - sqrt(11)))
checks.append((phi, "tan(7π/66) + 4 sin(4π/66) − 4 sin(20π/66) + 4 sin(28π/66) − √3",
               tan(7) + 4 * sin(4) - 4 * sin(20) + 4 * sin(28) - sqrt(3)))
phi, inv, sin, cos, sqrt = field(70)
tan = lambda m: sin(m) * inv(cos(m))
checks.append((phi, "tan(9π/70) − 4 sin(16π/70) + 4 sin(24π/70) − 4 sin(32π/70) + √7",
               tan(9) - 4 * sin(16) + 4 * sin(24) - 4 * sin(32) + sqrt(7)))
phi, inv, sin, cos, sqrt = field(84)
checks.append((phi, "sin(5π/84)/sin(20π/84) + 2 sin(5π/84) − 2 sin(15π/84) + 2 sin(31π/84) − √2",
               sin(5) * inv(sin(20)) + 2 * sin(5) - 2 * sin(15) + 2 * sin(31) - sqrt(2)))
# control: one sign flipped must not be zero
phi, inv, sin, cos, sqrt = field(70)
tan = lambda m: sin(m) * inv(cos(m))
checks.append((phi, "control: tan(9π/70) − 4 sin(16π/70) + 4 sin(24π/70) + 4 sin(32π/70) + √7",
               tan(9) - 4 * sin(16) + 4 * sin(24) + 4 * sin(32) + sqrt(7)))
for phi_n, name, d in checks:
    print("zero" if (d % phi_n) == 0 else "NOT zero", "\t", name)
```

</details>

The identities come from a search for short trigonometric identities: https://github.com/nmoinvaz/math-identities (`results/sympy_check.tsv`, `scripts/sympy_check.py`).


### A fix for sec, csc and cot

Rewriting them in `_minpoly_compose` fixes the first part:

```diff
diff --git a/sympy/polys/numberfields/minpoly.py b/sympy/polys/numberfields/minpoly.py
index 116d3a0..5bec8ac 100644
--- a/sympy/polys/numberfields/minpoly.py
+++ b/sympy/polys/numberfields/minpoly.py
@@ -15,7 +15,7 @@
 from sympy.functions.elementary.complexes import conjugate
 from sympy.functions.elementary.exponential import exp
 from sympy.functions.elementary.miscellaneous import sqrt, cbrt
-from sympy.functions.elementary.trigonometric import cos, sin, tan
+from sympy.functions.elementary.trigonometric import cos, cot, csc, sec, sin, tan
 from sympy.ntheory.factor_ import divisors
 from sympy.utilities.iterables import subsets
 
@@ -626,6 +626,12 @@ def _minpoly_compose(ex, x, dom):
         res = _minpoly_cos(ex, x)
     elif ex.__class__ is tan:
         res = _minpoly_tan(ex, x)
+    elif ex.__class__ is sec:
+        res = _minpoly_compose(1/cos(ex.args[0]), x, dom)
+    elif ex.__class__ is csc:
+        res = _minpoly_compose(1/sin(ex.args[0]), x, dom)
+    elif ex.__class__ is cot:
+        res = _minpoly_compose(1/tan(ex.args[0]), x, dom)
     elif ex.__class__ is exp:
         res = _minpoly_exp(ex, x)
     elif ex.__class__ is CRootOf:
```

With it, the 27 tests in `test_minpoly.py` pass on master (4cecfa4). `sec`, `csc` and `cot` at π/7, `cot(3π/10)`, `sec(2π/5) + csc(π/12)` and `4 cos(π/7) − sec(2π/7) − 2` give the right minimal polynomials, the last one `x`. `sec(π√2)` and `cot(π√2)` still raise `NotAlgebraic`.

Would you like a PR for this, with tests next to the `tan` ones in `test_minpoly.py`?

Disclosure: Claude (Anthropic) drafted this issue, ran the timings and wrote this patch.

