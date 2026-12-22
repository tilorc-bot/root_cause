# Cause of issue 30234

`_meijerint_indefinite_1` finishes by calling `powdenest(..., polar=True)`, which rewrites `sqrt(x**2)` to `x`. That identity holds for polar numbers, but `x` is an ordinary complex symbol, for which `sqrt(x**2)` is `-x` in the left half-plane. The expression before this call is correct at the reported point `x = -2 + I/10`; the expression after it is not.

The one failing check, `derivative equals integrand at -2 + 0.1*I`, has this single cause. A second defect, described below, affects other points, which no check covers.

## What goes wrong

1. `_rewrite1` writes the integrand as a constant times a G-function of `x**2*exp_polar(I*pi)`. The antiderivative is then `x` times a G-function that depends on `x` only through `x**2`.
2. `hyperexpand` expands that G-function. With `s = sqrt(x**2)`, the `Abs(x**2) > 1` branch contains `pi/(2*s) - I*acosh(s)/s`. This part comes from `HyperRep_asin1._expr_big`.
3. The final `powdenest` replaces `s` by `x`, so `x*acosh(s)/s` becomes `acosh(x)`.

Step 3 matters because `acosh(s)/s` is not an even function of `s`. For `Re(x) < 0`, principal `sqrt(x**2)` is `-x`, so the correct term is `-acosh(-x)`. That differs from `acosh(x)` by more than a constant: the derivative has the opposite sign. The other term, `I*sqrt(x**2 - 1)/x`, is unaffected, so the result is a sum of one right and one wrong term. This is why the error in the issue is not a plain sign flip.

For `Abs(x) < 1` the same replacement is harmless, because `asin(s)/s` is even in `s`.

## Where

`sympy/integrals/meijerint.py`, `_meijerint_indefinite_1`, lines 1736-1740:

```python
        r = hyperexpand(r.subs(t, a*x**b), place=place)

        # now substitute back
        # Note: we really do want the powers of x to combine.
        res += powdenest(fac_*r, polar=True)
```

`sympy/simplify/powsimp.py`, `powdenest`, does what its docstring says for `polar=True` ("simplifications on the Riemann surface of the logarithm"):

```python
    if polar:
        eq, rep = polarify(eq)
        return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

`polarify` replaces `x` by a polar dummy, the powers combine, and `unpolarify` puts the ordinary `x` back. Nothing records that the result now holds only where `sqrt(x**2) == x`.

## How I know

**Trace.** I wrapped the functions in the pipeline and printed their input and output. `hyperexpand` returns the expression with `sqrt(x**2)`; the next call, the `powdenest` above, returns it with `x`.

**Values of the G-function.** I evaluated the G-function itself, `hyperexpand` of it, and `powdenest(..., polar=True)` of that:

| x | G-function | after `hyperexpand` | after `powdenest` |
|---|---|---|---|
| `-2 + I/10` | 3.722 - 1.503*I | 3.722 - 1.503*I | **-18.55 + 6.73*I** |
| `2 - I/10` | 3.722 - 1.503*I | same | same |
| `-1/2 + I/10` | 3.620 - 0.035*I | same | same |
| `2 + I/10` | 3.722 + 1.503*I | **3.868 - 1.706*I** | 3.868 - 1.706*I |

At the reported point the value is right until `powdenest`.

**Intervention.** I replaced only line 1740 by `res += unpolarify(fac_*r)`, which keeps `sqrt(x**2)`, and ran `repro.py` with `run_checks.py`: all four checks pass. This was a probe, not a proposed fix. The derivative then also became right at `-2`, `-4` and `-3 + 2*I`, where it was wrong before.

**Term by term.** At `-2 + I/10`, the derivative of `-I*acosh(x)` is the negative of `1/sqrt(1 - x**2)`, that of `-I*x*acosh(s)/s` equals it, and the derivative of `I*sqrt(x**2 - 1)/x` is right.

## A second defect at other points

The triage also found `2 + I/10` to be wrong. This is not the `powdenest` step: the table shows `hyperexpand` is already wrong there, and the probe does not change the result.

`HyperRep._eval_rewrite_as_nonrep` (`sympy/functions/special/hyper.py`) picks one closed form for `Abs(z) > 1`, using the branch number `n` that `extract_branch_factor` reads from the constant factor `exp_polar(2*I*pi)`:

```python
        x, n = self.args[-1].extract_branch_factor(allow_half=True)
        ...
        return Piecewise((big, abs(x) > 1), (small, True))
```

The argument of the symbolic `x**2` is not considered. The chosen form, with `sqrt(x**2 - 1)` standing for `I*sqrt(1 - x**2)`, matches the principal value for `Im(x**2) <= 0` and has the wrong sign for `Im(x**2) > 0`. At the reported point `Im(x**2) = -0.4`, so this does not contribute. At `-2 - I/10` both defects act. I located this one from the values above and by reading the code; I did not test it by changing that code.

## Related issues

The polar rewrite also happens twice inside `hyperexpand` (`sympy/simplify/hyperexpand.py`): at the end of `_hyperexpand` (line 2059) and in `_meijergexpand` (lines 2379-2380, or line 2242 when a direct formula is found). I ran other issues' examples with the final call skipped, and with all three skipped.

**Right for `x < 0` once the final call alone is skipped:** #23566, #30231, the first integral of #30236, and the "complex shifted radical" example of #30430. In #23566 a member already pointed at this `powdenest` call as the place "where `sqrt(x**2)` becomes `x`".

**Right only when all three are skipped:** the second integral of #30236, two examples of item 5 of #30319, and the antiderivative behind #18060. #25123 calls `hyperexpand` directly, so only the two calls there apply; skipping both gives the right value at `y = -1`.

These are listed in `cause.json`. #23566 is the closest match: the same `acosh(x)` term is wrong for the same reason. None of them is an exact duplicate, as the integrands differ.

Considered and rejected:

- **#29900** (`sin(x**3)`, `x` negative): skipping the final call changes nothing, and the result is right for a plain symbol. The assumption on `x` matters there. It is a sign loss of a similar kind, but in a different step.
- **#30685** (`(1 + sqrt(1 - x**2))**3`): the reported errors, at `x = 1/2` and on `(-1, 1)`, remain with all three calls skipped. Its antiderivative also has this issue's error for `x < -1`, which that issue does not report.
- **#30430, other examples tried:** `erf(x**3)` at `x = I` stays wrong. `(a/sqrt(x**2 + a**2))**3` and `(b + x)**(-a)`, with negative `a` or `b`, stay wrong when the final call is skipped; I did not try them with all three skipped.
- **#29792, #30404, #31365, #21549:** the wrong definite integrals are unchanged with all three calls skipped.
- **#30484:** the interval is positive, and a comment there traces it to a full turn in the G-function argument. My run with the calls skipped hit its time limit, so this rests on reading.
- **#20982, #22126** (closed): same symptom, but both examples now give a right antiderivative on master.
- **#25786** (closed): its discussion covers this `powdenest` call and assumptions on `x`. I read it but did not run it.
- **#25052:** the main example is about `_eval_interval` on a `Piecewise`. A comment there led to #25123.
- **#13850** (`log(x)/(1 + x)`): wrong branch of `polylog` for positive `x`, where `sqrt(x**2) == x`. Read only.
- **#31287:** a long review of `sympy/integrals`. I searched it for `powdenest`, `meijer` and `sqrt(x**2`; no matching line described this rewrite. I did not read it in full.

How I searched: all issues labelled `integrals.meijerg` by title, then text searches over all issues for `powdenest`, `Abs(x**2)` conditions, and sign or branch wording near square roots of quadratics. I did not read every hit, did not search the mpmath tracker or the discussions, and looked at pull requests only where an issue led to them.

## What I did not check

- Whether skipping the rewrite breaks other integrals or SymPy's tests. With all three calls skipped, `erf(x**3)` became wrong at real negative `x`, so the calls are not simply redundant.
- Two other `powdenest(..., polar=True)` calls in `meijerint.py` (lines 982 and 1326), which I did not trace.
- Whether the first release with this line already gave this result. The comment above it dates from 2012 or earlier.
- Points on the cut `Abs(x) = 1`, and parameters other than those in the examples.
