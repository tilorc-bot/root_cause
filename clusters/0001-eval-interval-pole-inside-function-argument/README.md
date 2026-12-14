# 0001: `Expr._eval_interval` misses a jump when the pole is inside a function's argument

| | |
| --- | --- |
| **Issues** | [sympy/sympy#30319](https://github.com/sympy/sympy/issues/30319), example 4 only ("Some wrong result answers from integrate()") and [sympy/sympy#31760](https://github.com/sympy/sympy/issues/31760) ("`integrate` returns a negative value for a positive integrand") |
| **Relation** | Partial: one of the six examples in #30319 shares the cause of #31760 |
| **Evidence level** | `code-reading` for both members: both reproduced on unpatched SymPy, and for example 4 the missing term was shown to equal the antiderivative's jump; that both are missed by the same check in `_eval_interval` was established by reading the code, not by an experiment. Not tested against the fix proposed in #31760 |
| **Checked at** | SymPy commit [`0e56a08`](https://github.com/sympy/sympy/commit/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25) |
| **Recorded** | 2026-12-13 |

## Shared root cause

Definite integration evaluates the antiderivative at the bounds and corrects
for jumps at singularities it detects between them. The singularity check in
[`sympy/core/expr.py`, lines 1047–1050](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/core/expr.py#L1047-L1050)
only looks at zeros of the whole expression's denominator and zeros of `log`
arguments. A pole inside the argument of another function (`atan`, `erf`, ...)
is not found, so the jump it causes in the antiderivative is not corrected and
the result is off by exactly that jump.

## Evidence

### #30319, example 4

```python
>>> integrate(atan((3*x - x**3)/(1 - 3*x**2)), (x, 0, sqrt(3)))
-3*log(4)/2
```

The correct value is `pi/sqrt(3) - 3*log(2)`.

- **Antiderivative**: SymPy finds
  `x*atan(x**3/(3*x**2 - 1) - 3*x/(3*x**2 - 1)) - 3*log(x**2 + 1)/2`.
- **Jump**: the `atan` argument has a pole at `x = 1/sqrt(3)`, so the
  antiderivative jumps there. The one-sided limits differ by
  `sqrt(3)*pi/3 = pi/sqrt(3)`, which is exactly the term missing from the
  result.
- **Why it is missed**: the denominator of the whole expression is just `2`,
  and `log(x**2 + 1)` has no real zeros, so the check finds no singularity.
- **Confirmation**: splitting the integral at `1/sqrt(3)` gives
  `sqrt(3)*pi/3 - log(8)`, which is the correct value.

### #31760

```python
>>> integrate(exp(-1/x**2)/x**2, (x, -1, 1))
-sqrt(pi)*erf(1)
```

The correct value is `sqrt(pi)*erfc(1)`. The antiderivative is
`-sqrt(pi)*erf(1/x)/2`, with the pole inside `erf` instead of `atan`. The
mechanism and the missed check are the same.

## Differences

- **Integrand**: in #31760 the integrand is continuous and only the
  antiderivative jumps. In example 4 the integrand itself jumps at
  `1/sqrt(3)`, from `pi/2` to `-pi/2`. The true antiderivative is still
  continuous, so the jump in SymPy's antiderivative is the same kind of
  artifact.
- **Which part of the proposed fix applies**: from reading the diff in #31760,
  the fixed-pole part should cover example 4, since it adds poles of rational
  arguments of `atan` to the singularity set and takes limits of the whole
  primitive. The moving-pole helper would not apply, because the term is
  `x*atan(...)` rather than a constant times `atan(1/p(x))`.

## Not checked

- Whether the patch proposed in #31760 actually fixes example 4. The patch was
  not applied; the claim above comes from reading the diff.
- The other examples in #30319. Example 1 (`Abs(sin(n*x))`) is also a
  definite-evaluation problem according to the maintainer's comment on the
  issue, but it does not involve a pole in a rational argument and was not
  investigated. Examples 2, 3, 5 and 6 were not looked at.
