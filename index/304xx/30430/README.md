# 30430: Outstanding meijerg problems from older issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30430](https://github.com/sympy/sympy/issues/30430) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2026-09-05 |
| **Updated** | 2026-11-10 |

## Body

I had codex dig through all issues and PRs to do with the meijerg integration algorithm because I want to collect data to help with fixing some of the longstanding meijerg bugs.

This issue collects together all of the examples found where an issue was closed but an example mentioned in the issue or similar to the issue did not get fixed.

# Everything below here is a summary from GPT sol

## Checklist

  - [ ] Negative parameter in line-charge integrals (#2537)
  - [ ] Negative `h` in the nested radical integral (#10211)
  - [ ] Forced Meijer G sign error for `x*sqrt(Abs(x))` (#21549)
  - [ ] Complex shifted radical antiderivative (#23583)
  - [ ] Complex branch failure for `erf(x**3)`
  - [ ] Negative-scale sign error for shifted powers
  - [ ] Forced Meijer G limitation remaining after #21166

## Meijer G integration bugs remaining after related issues were closed

The examples below still fail on current master. Some are extensions of examples from closed issues or a merged PR; two were found while checking existing `test_meijerint.py` regression cases and do not appear to have an issue of their own.

The common pattern is that a formula works on the positive real values used by the original regression test but loses a sign or selects the wrong branch for a negative parameter or a complex value. The checks below compare a returned antiderivative's derivative with the original integrand, or compare a definite integral with an independent elementary result.

Tested with SymPy `1.15.0.dev` at commit `57f89985b6d2d99599ff637f143e1a77359cce15`.

## Negative parameter in line-charge integrals

Related issue: https://github.com/sympy/sympy/issues/2537

```python
from sympy import *

x, a, w = symbols('x a w', real=True)

f1 = (a/sqrt(x**2 + a**2))**3
F1 = integrate(f1, x, meijerg=True)
print(F1)
# x/sqrt(1 + x**2/a**2)
print((diff(F1, x) - f1).subs({x: 1, a: -2}).simplify())
# 16*sqrt(5)/25, but this must be 0

I1 = integrate(f1, (x, -w, w), meijerg=True)
print(I1.subs({a: -2, w: 1}), (2*a*w/sqrt(w**2 + a**2)).subs({a: -2, w: 1}))
# 4*sqrt(5)/5  -4*sqrt(5)/5

f2 = a/sqrt(x**2 + a**2)**3
F2 = integrate(f2, x, meijerg=True)
print(F2)
# x/(a**2*sqrt(1 + x**2/a**2))
print((diff(F2, x) - f2).subs({x: 1, a: -2}).simplify())
# 4*sqrt(5)/25, but this must be 0
```

Both integrands are odd in `a`, but the returned formulas effectively discard its sign. The definite integral is therefore positive at `a = -2` although the integrand is negative throughout the interval. The same failures occur without `meijerg=True`.

This issue was closed automatically by #11896 after its positive-parameter examples were fixed. No negative assumption or negative substitution was included in those regression tests, so the remaining parameter-sign error was not exposed.

## Negative `h` in the nested radical integral

Related issue: https://github.com/sympy/sympy/issues/10211

```python
from sympy import *

x, y, h, w = symbols('x y h w', real=True)
f = 1/sqrt((y - x)**2 + h**2)**3

result = integrate(f, (x, 0, w), (y, 0, w), meijerg=True)
expected = 2*(sqrt(h**2 + w**2) - sqrt(h**2))/h**2

print(result)
# 2*sqrt(1 + w**2/h**2)/h - 2/h
print(result.subs({h: -1, w: 1}))
# 2 - 2*sqrt(2) < 0
print(expected.subs({h: -1, w: 1}))
# -2 + 2*sqrt(2) > 0
```

The integrand only contains `h**2`, so its value cannot change when `h` is replaced by `-h`; it is also nonnegative on the integration square. The returned formula changes sign and becomes negative for `h = -1`. The same failure occurs with default integration.

This issue was also closed by #11896. That PR's regression test used an unrestricted `h` symbol but only checked the returned symbolic form; the form is correct when `h > 0` and its hidden sign error was not tested by substituting `h < 0`.

## Forced Meijer G path still has the sign error from #21549

Related issue: https://github.com/sympy/sympy/issues/21549

```python
from sympy import *

x = symbols('x')
f = x*sqrt(Abs(x))

print(integrate(f, (x, -1, 0)))
# -2/5  (correct)
print(integrate(f, (x, -1, 0), meijerg=True))
# 2/5   (wrong)
```

The integrand is negative on `(-1, 0)`, and direct elementary integration gives `-2/5`. The forced Meijer G route returns the opposite sign.

The issue was closed after #21404 fixed the result in `heurisch`, which is the path used by default integration. The independent Meijer G path was not fixed or covered by the added regression test.

## Complex shifted radical still has an incorrect antiderivative

Related PR: https://github.com/sympy/sympy/pull/23583

```python
from sympy import *

x = symbols('x')
f = 1/sqrt((x - I)**2 - 1)
F = integrate(f, x, meijerg=True)

print(F)
# Piecewise((acosh(x - I), Abs((x - I)**2) > 1),
#           (-I*asin(x - I), True))
print(N(diff(F, x).subs(x, -2)))
# -0.402247932095355 + 0.248602893939289*I
print(N(f.subs(x, -2)))
#  0.402247932095355 - 0.248602893939289*I
```

The derivative of the returned expression is the negative of the integrand at `x = -2` (and also at `x = -1/2`). The same Piecewise result is returned by default integration.

#23583 was merged because it fixed the `manualintegrate` result related to #23566. During review, the separate wrong Meijer G result was explicitly retained as a characterization test rather than fixed, so merging the PR did not resolve this branch error.

## Existing `erf(x**3)` regression formula fails for complex `x`

No previous issue was found. This was discovered from the existing `test_branch_bug` in `sympy/integrals/tests/test_meijerint.py`.

```python
from sympy import *

x = symbols('x')
f = erf(x**3)
F = integrate(f, x, meijerg=True)

print(N(diff(F, x).subs(x, I)))
# -7.96895597667091 - 15.4530623936712*I
print(N(f.subs(x, I)))
# -1.65042575879754*I
```

An antiderivative must differentiate back to the integrand wherever both are regular. These values differ substantially at `x = I`. The existing test applies `powdenest(..., polar=True)` before comparing derivatives, which can conceal exactly this kind of branch disagreement; it does not test an ordinary complex point numerically.

## Existing shifted-power regression formula loses the sign of `b`

No previous issue was found. This was discovered from the existing shifted linear-substitution coverage in `sympy/integrals/tests/test_meijerint.py`.

```python
from sympy import *

x, a, b = symbols('x a b')
f = (b + x)**(-a)
F = integrate(f, x, meijerg=True)

print(F)
# -b*(1 + x/b)**(1 - a)/(a*b**a - b**a)
print(diff(F, x).subs({x: 3, b: -2, a: S.Half}).simplify())
# -1
print(f.subs({x: 3, b: -2, a: S.Half}).simplify())
# 1
```

At `x = 3`, `b = -2`, and `a = 1/2`, the base `b + x` is positive and the integrand is exactly `1`, but the derivative of the returned antiderivative is `-1`. The existing regression examples use fixed positive shifts such as `x - 1`; they do not exercise a symbolic negative scale in the normalized factor `1 + x/b`.

## Remaining limitation after #21166

Related issue: https://github.com/sympy/sympy/issues/21166

```python
from sympy import *

x = symbols('x', real=True)
f = sin(x/sqrt(Abs(x)))

print(integrate(f, (x, -1, 1)))
# 0
print(integrate(f, (x, -1, 1), meijerg=True))
# -2*cos(1) + Integral(sin(x/sqrt(-x)), (x, -1, 0)) + 2*sin(1)
```

The original wrong result is fixed: default integration now uses the corrected `heurisch` path and returns `0`, as expected because the integrand is odd. The forced Meijer G path still leaves half of the split integral unevaluated. This is a related Meijer G limitation rather than a remaining wrong value from the original issue.

The issue was closed when #21404 fixed the actual wrong-result source in `heurisch`. That closure was appropriate; the forced-Meijer-G limitation was outside the scope of the fix.

