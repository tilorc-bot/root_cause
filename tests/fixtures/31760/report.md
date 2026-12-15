# 31760: `integrate` returns a negative value for a positive integrand

> Assembled by hand to show the proposed entry format. The findings and the
> checks are the model's, from the test run of 14 December 2026
> (gpt-6.3-astra, high); the wording was condensed by hand. No run has
> produced a report in this form yet.

## What is wrong

`integrate(exp(-1/x**2)/x**2, (x, -1, 1))` returns `-sqrt(pi)*erf(1)`. The
correct value is `sqrt(pi)*erfc(1)`. The result is missing a contribution of
`sqrt(pi)`.

## Where

`Expr._eval_interval` in `sympy/core/expr.py` evaluates the primitive at the
bounds and corrects for jumps at the singularities it detects between them. It
checks the denominator of the whole primitive and the zeros of logarithm
arguments. The primitive here is `-sqrt(pi)*erf(1/x)/2`, whose pole is inside
the argument of `erf`, so the jump at zero is not found.

## Shares a cause with

- **[30319](https://github.com/sympy/sympy/issues/30319), example 4.**
  `integrate(atan((3*x-x**3)/(1-3*x**2)), (x, 0, sqrt(3)))` returns
  `-3*log(4)/2`, missing `pi/sqrt(3)`. Both integrals reach
  `Expr._eval_interval` with denominator 2 and an empty singularity set.
  Splitting at `1/sqrt(3)` recovers the missing term. Adding a singularities
  lookup in memory detected `1/sqrt(3)` and `0` respectively and restored both
  exact answers.
- **[30084](https://github.com/sympy/sympy/issues/30084), the definite
  integral of `1/(sqrt(2)+cos(x))` over `[0, 2*pi]`.** It returns 0. The
  primitive contains two logarithms whose arguments have a `tan(x/2)` pole at
  `pi`. The same in-memory lookup detected `pi` and restored `2*pi`. The
  broader trigonometric proposals in that issue are separate.

## Considered and ruled out

- **[31017](https://github.com/sympy/sympy/issues/31017), W4, W5 and C1:
  related.** These involve branch choices, endpoint values or invalid
  rewrites, without an isolated pole inside an argument.
- **[31758](https://github.com/sympy/sympy/issues/31758): related.** A
  separate loss of limit direction. Fixing it in memory left this issue's
  integral wrong.
- **[31467](https://github.com/sympy/sympy/issues/31467),
  [19645](https://github.com/sympy/sympy/issues/19645),
  [28894](https://github.com/sympy/sympy/issues/28894): unrelated.**

## Not checked

- No fix was written, because the run was not asked for one. The experiments
  above patched SymPy in memory.
- The other examples in 30319.
