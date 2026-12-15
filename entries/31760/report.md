`Expr._eval_interval` misses finite jumps at poles inside function arguments. It also evaluates symbolic endpoints before it knows whether a pole coincides with a bound or which way the interval runs.

## Where the wrong value appears

I ran the 50 checks on SymPy `3de2294ddce7` with temporary wrappers around `Expr._eval_interval`, `solveset` and `limit`. I recorded the expression received by the interval method, the equations it sent to the solver, the limits it took and the value it returned. The 38 failures divide into four groups below. I refer to the integration variable as `x` even when SymPy introduced a dummy.

For the definite integrals, `Integral.doit` in `sympy/integrals/integrals.py` passed the ordinary terms of the primitive to this call at lines 954–956.

```python
evalued = Add(*others)._eval_interval(x, a, b)
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
function = uneval + evalued + evalued_pw
```

For the Gaussian it passed `F = -sqrt(pi)*erf(1/x)/2`. For `sin(1/x)/x` it passed `-Si(1/x)`. I differentiated both primitives and obtained zero for `cancel(F.diff(x) - integrand)` away from zero. In both cases line 954 already returned the wrong answer. The direct interval checks bypass integration altogether.

### Fixed interior poles (13 failures)

In `sympy/core/expr.py`, `Expr._eval_interval` starts with the endpoint difference. Lines 1038–1051 restrict the search for interior singularities to the denominator of the entire cancelled expression and zeros of log arguments.

```python
value = B - A

if a.is_comparable and b.is_comparable:
    if a < b:
        domain = Interval(a, b)
    else:
        domain = Interval(b, a)
    # check the singularities of self within the interval
    # if singularities is a ConditionSet (not iterable), catch the exception and pass
    singularities = solveset(self.cancel().as_numer_denom()[1], x,
        domain=domain)
    for logterm in self.atoms(log):
        singularities = singularities | solveset(logterm.args[0], x,
            domain=domain)
```

Only points in that set reach lines 1057–1062.

```python
if not s.is_comparable:
    continue
if (a < s) == (s < b) == True:
    value += -limit(self, x, s, "+") + limit(self, x, s, "-")
elif (b < s) == (s < a) == True:
    value += limit(self, x, s, "+") - limit(self, x, s, "-")
```

For the Gaussian the only solver input was `2`, giving `EmptySet`. The factor `1/x` is inside `erf`. The two endpoint values therefore gave `-sqrt(pi)*erf(1)`. Splitting at zero instead triggered limits of `sqrt(pi)/2` from the left and `-sqrt(pi)/2` from the right. Adding the changes on the two halves includes their difference, `sqrt(pi)`. The reversed integral loses the opposite term.

I repeated the checks with one diagnostic intervention. In the call at line 1047 I included the known pole in the returned set for fixed primitives, zero here and `1/sqrt(3)` for #30319 example 4. The original limit and arithmetic code ran unchanged. These 13 failures became passes, with all 12 original passes preserved.

| Checks | Left limit minus right limit for increasing bounds |
|---|---|
| Gaussian full interval, reversed bounds, asymmetric crossing | `sqrt(pi)` |
| `atan` fixed and reverse intervals, `Si` fixed interval | `-pi` |
| `erf` and `tanh` fixed intervals, `erf` nonconstant numerator | `-2` |
| `erfc` fixed interval | `2` |
| `Si` integrate sine over x | `pi` |
| Mixed primitive, same jump direction | `-4` |
| #30319 example 4 | `pi/sqrt(3)` |

The squared `erf`, double pole and cancelling sum have equal limits. The `atan` derivative control passed because integration produced the continuous `-atan(x)`.

### Shifts into the interior (10 failures)

These are Real shift at zero and one half, Unconstrained shift at zero, all five “shift to centre” checks for individual functions, the mixed shift to centre and the integrated `tanh` derivative at zero.

For `H(1/(x-a))` the solver again saw only a constant. The returned expression was `H(1/(1-a)) - H(1/(-1-a))`, with no condition on the location of `a`. Substitution acts on that expression alone. For the Gaussian, splitting the specialized primitive at either 0 or 1/2 increased the unsplit value by exactly `sqrt(pi)`. The shifts outside the interval and the imaginary shift have no crossing and passed.

There is a second obstacle here. Solving `x-a` separately on the interval gave `Intersection({a}, Interval(-1, 1))`. Even when I supplied the simpler set `{a}` directly to the loop for `erf`, it took no limits and returned the same expression. Both the real symbol and the unconstrained symbol have `is_comparable == False` at line 1057.

### Shifts onto endpoints (13 failures)

These are the two Real shift endpoints, both endpoints for each of the five functions and the integrated `tanh` derivative at shift one. In the same method, `_eval_endpoint` tests the current substitution at lines 1014–1020.

```python
C = self.subs(x, c)
if C.has(S.NaN, S.Infinity, S.NegativeInfinity,
         S.ComplexInfinity, AccumBounds):
    if (a < b) != False:
        C = limit(self, x, c, "+" if left else "-")
    else:
        C = limit(self, x, c, "-" if left else "+")
```

With a symbolic shift neither endpoint triggered the test. Only later did setting the shift to ±1 produce `zoo` inside the function or `nan` for `tanh`. The interior loop also requires strict inequalities. I reversed the order of operations for both endpoints of all five primitives. Substituting first triggered the inward limit in every case, for example `-1` for `tanh(1/(x-1))` at the upper end. Integrating the Gaussian with shift ±1 already specified gave `sqrt(pi)*erfc(1/2)/2` in equivalent form both times.

### Symbolic upper bound (2 failures)

For `Si(1/x)` from 0 to real `a`, the equality test in `Expr._eval_interval` at lines 1026–1027 runs before substitution.

```python
if a == b:
    return S.Zero
```

Here the method's bounds are `0` and the symbol. They are structurally different. Also, the undecided relation `0 < a` compares unequal to `False` at line 1017. The trace showed a right limit of `pi/2` at zero and the result `Si(1/a) - pi/2`. Setting the upper bound to zero afterwards leaves `Si(zoo) - pi/2`. Setting it to -1 gives the wrong sign on the limit term. With the bound specified first, zero returned 0 immediately and -1 selected the left limit `-pi/2`. The positive control selected the right limit in either order.

## Related issues

I searched the offline SymPy issue titles, bodies and comments for references to #31760 and #30319, `_eval_interval`, jumps, discontinuities, singularities, symbolic bounds, reciprocal arguments and wrong definite integrals. I followed links among the trigonometric reports. I counted a shared interior cause when a pole inside a primitive's function argument was absent from the candidate set and its two finite limits accounted for the error.

### #30319

**Example 4 is a duplicate.** I ran the reported integral of `atan((3*x-x**3)/(1-3*x**2))` from 0 to `sqrt(3)`. The traced primitive was equivalent to

```python
x*atan((x**3-3*x)/(3*x**2-1)) - 3*log(x**2+1)/2
```

Its derivative simplified to the integrand off the pole. The separate handling of arctangents in `Integral.doit` (line 889) left this unchanged. In `sympy/integrals/integrals.py`, `_atan_floor_correction` at lines 125–127 only proceeds for arguments containing a tangent or cotangent.

```python
parts = [i for i in ordered(atan_arg.atoms(tan, cot)) if i.has(x)]
if not parts:
    return None
```

The interval solver tested `2` and `x**2+1`, both with empty results. At `s = 1/sqrt(3)` the arctangent goes from `pi/2` to `-pi/2`. Supplying `s` changed `-3*log(4)/2` to `pi/sqrt(3) - 3*log(4)/2`. This is the same finite-interval error with a rational argument as the direct `atan` example here. The coefficient `x` accounts for the size of the missing term.

**Example 3 shares the cause.** With `P = x**3 - 4*x` I ran

```python
integrate((P*sin(x) + P.diff(x)*cos(x))/(P**2 + cos(x)**2), (x, -oo, oo))
```

An initial run exceeded 90 seconds. A fresh run returned 0 and traced `-atan(cos(x)/P)` with zero limits at both infinities and only `1` sent to the solver. I verified the derivative by cancellation. Supplying `{-2, 0, 2}` to the interval calculation gave left and right limits of `-pi/2` and `pi/2` at each point and a total of `-3*pi`. I classified this separately because it involves a nonrational argument and three poles on an unbounded interval.

### #20370, #23613 and #26283

These share the missed inner pole. They involve a trigonometric pole inside a pair of complex logarithms, so the rational arguments in #31760 cover a different set of inputs.

I ran `integrate(g, (x, 0, 2*pi))` with the reported symbolic parameters, then substituted the values below. I captured the corresponding primitive from the interval call and specialized it separately.

| Issue | Integrand `g` and substitution | Returned | With `pi` supplied to the interval calculation |
|---|---|---|---|
| #20370 | `1/(1+a*cos(x))`, positive `a` set to `1/2` | 0 | `4*pi/sqrt(3)` |
| #23613 | `1/(C+cos(x))`, `C = 1000` | 0 | `2*pi/sqrt(999999)` |
| #26283 | `cos(x)/(2*pi*(A-cos(x)))`, `A = 2` | -1 | `2/sqrt(3) - 1` |

In each specialized primitive the logs have arguments `tan(x/2) ± I*d` for a positive constant `d`. Neither argument vanishes on the interval. I obtained `EmptySet` for both log tests and for each whole denominator. The pole of `tan(x/2)` at `pi` is invisible to all three tests. The measured left-minus-right differences at `pi ± 10**(-20)` were approximately 7.25519746, 0.00628318845 and 1.15470054 respectively. The exact results in the last column also agreed numerically with integrating after substituting first. In those runs SymPy used arctangents with floor terms.

### Cases considered and excluded

- **#30319 example 1 and #25052** went through `Piecewise._eval_interval`. For `Abs(sin(2*x))` it treated the whole range from `pi/2` to `2*pi` as one piece. For `Abs(cos(x))` it passed `-sin(x)` on `[-pi/2, 0]`. The smooth pieces were already selected incorrectly. In **#21166** the two pieces now cancel exactly. #30319 example 2 concerns a separate Meijer G call and examples 5–6 concern indefinite results.
- **#30447, #30448, #16046 and #31017 W5** concern branch choices. For #30447 I traced a log argument equal to `-sqrt(2)` at zero. For #30448 the `b = 0` branch contained `log(exp(-I*x))`, and #16046 gave `-I*Ei(exp(I*x))`. The arguments cross cuts at finite nonzero values. The nested power in W5 likewise gave 2 across branch changes of `(x**(I/2))**I`. **#24004** gave 0 because the finite value of `atan2` at the fixed lower bound differs from its inward limit. None requires an argument to pass through infinity.
- **#7159, #7160 and #26778** gave `-I*pi`, `-2` and (after substitution) `-I*pi` respectively. Symbolic bounds skipped the entire interior search at line 1040. Their poles are explicit in a log argument or the whole denominator. The symbolic-bound failures here occur at an endpoint, where that search cannot affect the result. **#4215, #8440, #9270, #11079, #12133, #14040 and #14400** had detectable interior singularities with numeric bounds. The corresponding tests on master produced infinity or `nan`. **#12677** evaluated to `1/6` with no pole in the interval.
- **#5409 and #11877** concerned fixed endpoint directions. I observed the inward limits on master. **#23337** took the correct direction but the divergent logarithmic limit lost a finite imaginary part. **#4706** passed `-Si(x)` for `sin(x)/x` on the negative half, already wrong by differentiation. **#29751 and #31365** produced negative results with algebraic or hypergeometric primitives and no interior pole in a function argument.
- **#2354, #6278, #13749, #9569 and #11165** now gave the correct values with floor terms already present in the primitives. The double-angle form in **#8623** did too. Its original form exceeded 16 seconds and **#27050** exceeded 40 seconds in my tests, so I could not establish the cause of those reported results. **#20898 and #30084** describe the handling of trigonometric floor terms. **#29514** proposes a different integration method and reuses #20370.
- **#31279 E11** concerns a missing bound (`None`). **#31287 I11 and #31017 C1** describe a solver exception and a stalled set iteration respectively. Here the fixed-interval solver calls finished and returned empty sets.

### Scope

I tested master only. I did not test the proposed patch, survey historical releases, run the full SymPy suite or check arbitrary nested primitives, complex integration paths or every parameter regime in the related reports. I did not search mpmath, discussions or pull requests for duplicates. The tracker search was text-based and I did not reproduce every search hit. My classifications concern the specific examples above.
