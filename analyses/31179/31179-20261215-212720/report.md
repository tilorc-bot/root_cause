# Two independent errors in RootSum

At SymPy `3de2294ddc`, four checks lose the number of terms when the summand is constant in the root. Six checks lose the dependence of the roots on a parameter. Both errors occur in `sympy/polys/rootoftools.py`. I traced the arguments and results of `RootSum._eval_derivative`, `RootSum.new` and `RootSum._rational_case` while running the 21 checks.

## A constant is counted once

**Failing checks** — `cubic constant via new`, `double root symbolic constant via new`, `cubic log product`, `quadratic log product`.

`RootSum.__new__` (lines 1166–1169) counts all roots, including multiplicities.

```python
deg = poly.degree()

if not expr.has(var):
    return deg*expr
```

The separate class method `RootSum.new` (lines 1215–1216) exits before any summation.

```python
if not func.expr.has(*func.variables):
    return func.expr
```

With `Poly(x**3 + x + 1, x)` and `Lambda(x, 1)`, the ordinary constructor returned 3 and `.new` returned 1. For `Lambda(x, y)`, `.new` returned the same `y` for both `x - 2` and `(x - 2)**2`. Only the linear case has one term.

The trace showed that differentiating `log(w*y)` in the cubic and quadratic sums passed exactly `Lambda(w, 1/y)` to `.new` in both cases. Each individual derivative is correct. The early return makes both sums equal to `1/y`. Expanding the cubic first gave `3/y`. With `log(y - w)` the derivative still contains `w`, so the trace went through `_rational_case` and returned the correct logarithmic derivative `(3*y**2 + 1)/(y**3 + y + 1)`.

## Differentiation holds the roots fixed

**Failing checks** — `exponential sum`, `exponential sum at a=1`, `exponential with a in both roots and summand`, `sum of squares held`, `primitive a then x`, `primitive parameter derivative at x=2 a=1`.

`RootSum.free_symbols` (lines 1304–1306) includes the polynomial parameters.

```python
poly_syms = self.poly.free_symbols - {self.poly.gen}
return poly_syms | self.fun.free_symbols
```

The trace confirmed that differentiation with respect to `a` reached `RootSum._eval_derivative` (lines 1331–1334), even when `a` occurred only in the polynomial.

```python
def _eval_derivative(self, x):
    var, expr = self.fun.args
    func = Lambda(var, expr.diff(x))
    return self.new(self.poly, func, self.auto)
```

For a simple root `w(a)`, the derivative of `g(w(a), a)` is `g_a + g_w*w'(a)`. Here `expr.diff(x)` sees an independent bound symbol, so the sum receives only `g_a`.

* For `w**2 - a`, the trace showed `Lambda(w, 0)` for both `exp(w)` and the held `w**2`. Counting this zero twice still gives zero. Substituting the two roots first gives derivatives `sinh(sqrt(a))/sqrt(a)` and 2. Automatic evaluation of the squares produced `2*a` before differentiation and bypassed the error.
* For `exp(a*w)`, the trace showed `w*exp(a*w)`. Since `w' = w/(2*a)` away from zero, the omitted term is another `w*exp(a*w)/2`. This failure occurs even with a nonconstant derivative.

### The integral

`F = integrate(1/(x**3 - a), x)` has polynomial `27*a**2*w**3 - 1` and summand `g = w*log(x - 3*a*w)`. Its roots depend on `a` alone. Differentiating in `x` first gave the integrand. In `a`, the trace showed `_rational_case` summing `-3*w**2/(x - 3*a*w)` to `-x/(a*(x**3 - a))`.

I obtained the three explicit roots with `roots(F.poly, multiple=True)`. For each root `r` I evaluated the two chain rule terms separately, then differentiated each sum in `x`. At `(x, a) = (2, 1)` I obtained the following values.

| Sum over roots | Parameter derivative contribution | Its x derivative |
|---|---:|---:|
| `g.diff(a).subs(w, r)` | −0.285714285714 | 17/49 |
| `g.diff(w).subs(w, r)*r.diff(a)` | +0.278334545415 | −16/49 |
| Total | −0.007379740299 | 1/49 |

Symbolically, `cancel` gave zero for the first sum minus `F.diff(a)`, and for the total's x derivative minus `1/(x**3 - a)**2`. This locates the discrepancy before rational simplification. The total also agreed with the finite difference in the checks.

## Isolation experiments and limits

I reran the unchanged script with temporary Python wrappers in separate processes. In one run I evaluated just the constant calls to `.new` by constructing the raw sum with `_new` and calling `.doit()`, which enumerates roots with multiplicity (lines 1316–1321). In another I evaluated `self.doit().diff(t)` just when `t` occurred in the polynomial coefficients. All those sums expanded explicitly.

| Experiment | Constant failures | Parameter failures | Passes |
|---|---:|---:|---:|
| Original | 4 | 6 | 11 |
| Enumerate constant sums | 0 | 6 | 15 |
| Expand parameter-dependent roots first | 4 | 0 | 17 |
| Both | 0 | 0 | 21 |

I did not test differentiation at coalescing roots, degree changes or logarithm branch cuts, or sums whose roots cannot be expanded explicitly. The double-root check concerns constant summation only. I did not run the full SymPy test suite.

## Related issues

I found no other issue demonstrating either cause. I searched the local SymPy and mpmath issue bodies and comments for `RootSum` and spaced, hyphenated and underscored variants, finding 45 SymPy issues including this one. I also searched for references to #31179, sums over roots, differentiation of roots and parameter derivatives of integrals. I screened the hits for the two operations above. The following were the closest candidates.

* **#5231** reported unevaluated derivatives and later problems simplifying rational sums. I ran both fixed quintics with `w*log(x-w)`. The x derivatives passed `w/(x-w)` to `.new` and gave `(3*x**2-5)/(x**5-x**2+1)` and `(4*x-5)/(x**5-x+1)`, respectively. The bound-variable derivatives were zero. The follow-up with `log(x-w**2)` also gave the reported integrand. The polynomials are independent of x and the derived summands still contain w.
* **#31499** involved a symbol collision in `_rational_case`. At `7c969bc4bf` I reproduced the change from −2 to −3 on renaming `r` to `r0` in the direct polynomial sum, without differentiation. The integral derivative also failed only for `r0`. On master both names gave −2 and 1/13 in those tests. Commit `d8cd966f64` changed the temporary symbols in `_rational_case`. The trace showed fixed roots with respect to x and a nonconstant derived summand.
* **#31287, M8** uses a similar cubic. I ran `manualintegrate(1/(a+x**3), x).subs(a, 0)` and got zero. The polynomial becomes the constant −1 on substitution. Neither derivative evaluation nor `RootSum.new` ran.
* **#5571** uses the same logarithmic product but tests equality after factoring a repeated polynomial. I got equality without either traced operation. The historical discussion identifies inconsistent polynomial hashes. **#5232** likewise reports an ordering problem in comparing sums.
* **#23688** raised `NotImplementedError` in limit evaluation when I ran its quadratic example. **#5147** reports a lambda argument error at integral bounds. **#12131** concerns the form of an antiderivative. **#28657** and **#29637** report incorrect integration results, with root sums discussed as alternatives or earlier correct results.
* **#14371** concerns partial fractions with inexact repeated factors. **#31289** mentions protection of root sums during partial fraction decomposition. **#24915** proposes a root sum after an inverse-function calculation failed. **#5317** differentiates a single `RootOf` with respect to an absent variable. None reports either operation failing here.

I excluded pull requests, including #31183 and #31208, from the issue list. I did not search discussions, external links or attachments, rerun every historical example, or trace every integration report that omitted any mention of roots.
