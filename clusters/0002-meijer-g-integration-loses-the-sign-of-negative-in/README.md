<!-- provenance: model=gpt-6.3-astra reasoning_effort=high prompt_version=review-v1 date=2026-12-14 -->
*Written by gpt-6.3-astra (reasoning effort high, prompt review-v1) on 2026-12-14. Not reviewed by a person.*

# 0002: Meijer G integration loses the sign of negative inputs when denesting powers

# NNNN: Meijer G integration loses the sign of negative inputs when denesting powers

| | |
| --- | --- |
| **Issues** | [#30319](https://github.com/sympy/sympy/issues/30319) example 5 (all three primitives), [#23566](https://github.com/sympy/sympy/issues/23566) current `meijerg=True` case, [#30231](https://github.com/sympy/sympy/issues/30231) |
| **Relation** | Partial |
| **Status** | Reproduced |
| **Checked at** | SymPy `2ab88a235492ff3805a1fc2fe033147df403a78c` |
| **Recorded** | 2026-12-14 |

## Shared root cause

In `sympy/integrals/meijerint.py:1736–1740`, `_meijerint_indefinite_1` substitutes
`a*x**b` before `hyperexpand` and then calls `powdenest(..., polar=True)`.
The expansion itself also uses polar denesting in
`sympy/simplify/hyperexpand.py:2379–2380`. For these integrands, `b` is 2 or
−2. Combining the powers can replace a principal square root such as
`sqrt(x**2)` with `x`. This loses the distinction between the two real
components of the domain.

## Evidence

I used an unconstrained symbol and checked the derivative against the
integrand. Each ratio should be 1.

```python
from sympy import Symbol, acsc, cos, integrate, simplify, sqrt
x = Symbol("x")
cases = [
    (1/(x*sqrt(x**2-2)), {}),
    (sqrt(x**2-1)/x, {}),
    (x**2*cos(acsc(x)), {}),
    (1/sqrt(x**2-1), {"meijerg": True}),
    (sqrt(x**2-9)/x, {}),
]
for f, options in cases:
    F = integrate(f, x, **options)
    print(simplify(F.diff(x).subs(x, -4)/f.subs(x, -4)))
```

| Input | Observed ratio at −4 | With delayed substitution |
| --- | ---: | ---: |
| #30319 example 5a | −1 | 1 |
| #30319 example 5b | −1 | 1 |
| #30319 example 5c | −1 | 1 |
| #23566 | −1 | 1 |
| #30231 | 25/7 | 1 |

In a local experiment I changed only the timing of substitution in
`_meijerint_indefinite_1`. I expanded `r.subs(t, a*t)` and used
`powdenest(fac_*r, polar=True).subs(t, x**b)` in the sum. All five ratios
were then 1 at −4, −333/64 and 4. For #30231, the inverse sine retained
`3/sqrt(x**2)`. For #23566 the result retained the factor `x/sqrt(x**2)`
and the argument `sqrt(x**2)` of `acosh`.

## Differences

The default integration path for #23566 now gives a logarithmic primitive
and correct definite values on both tested components. Only its explicit
Meijer G path is included. The scale in #30231 changes the expansion
chosen for the same family as example 5b. Only part of the derivative
has the wrong sign there. Disabling polar denesting just at line 1740
corrected the two candidate ratios but left all three example 5 ratios
wrong. Delaying substitution covers the expansion step as well.

## Not checked

The experiment covers specific real points away from branch points. I did
not verify complex continuation, behavior at the endpoints, or the effect
of the substitution change on the full integration suite.

---

# NNNN: Piecewise integration applies one period of a sign inequality to the whole interval

| | |
| --- | --- |
| **Issues** | [#30319](https://github.com/sympy/sympy/issues/30319) example 1 (both frequencies), [#21387](https://github.com/sympy/sympy/issues/21387) |
| **Relation** | Partial |
| **Status** | Reproduced |
| **Checked at** | SymPy `2ab88a235492ff3805a1fc2fe033147df403a78c` |
| **Recorded** | 2026-12-14 |

## Shared root cause

`Integral.doit` rewrites the absolute value as a `Piecewise`.
`Piecewise._intervals` in `sympy/functions/elementary/piecewise.py:656–660`
calls `_solve_inequality` without the integration bounds.
`solve_univariate_inequality` restricts an unbounded search to one period
(`sympy/solvers/inequalities.py:579–582`). `Piecewise._eval_interval`
uses those intervals directly. The default branch then covers points
where the first sign condition holds in another period.

## Evidence

```python
from sympy import Abs, Symbol, cos, integrate, pi, sin
x = Symbol("x")
for n in (2, 3):
    print(integrate(Abs(sin(n*x)), (x, 0, n*pi)))
print(integrate(Abs(cos(x))*sin(x), (x, -pi, pi)))
```

| Input | Observed | With complete sign intervals |
| --- | ---: | ---: |
| #30319, n = 2 | 2 | 4 |
| #30319, n = 3 | 2/3 | 6 |
| #21387 | 1 | 0 |

I traced `Piecewise._intervals`. For sine the first branch ended at
`pi/n` and never recurred. For cosine it covered 0 to `pi/2` and
`3*pi/2` to `2*pi`, omitting `-pi/2` to 0. In a scratch run I replaced
only those returned intervals, retaining the original branch expressions
and default branch. I used `[2*k*pi/n, (2*k+1)*pi/n]` for k = 0 through 4
(clipped by the caller) and `[-pi/2, pi/2]` for cosine. The resulting
values match the areas of n² half-waves of area 2/n and the zero integral
of an odd function. The explicit piecewise control from #21387 also gave 0.

## Differences

Example 1 needs repetitions to the right of the initial period. #21387
needs the part of the previous period on the negative axis.

## Not checked

The interval replacements were specific to these bounds. I did not test
a general algorithm for other periodic inequalities or symbolic bounds.
