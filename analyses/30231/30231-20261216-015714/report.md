The Meijer G integrator applies polar power simplification to the expanded antiderivative, turning `asin(3/sqrt(x**2))` into `asin(3/x)` and reversing that term's derivative for real `x < -3`.

## Where the sign changes

I traced default `integrate(sqrt(x**2 - 9)/x, x)` with an unrestricted symbol on SymPy `3de2294ddc`. It reaches `_meijerint_indefinite_1` in `sympy/integrals/meijerint.py`. The substitution has `b = 2`, `a = exp_polar(-I*pi)/9` and `place = None`. Lines 1736–1740 run

```python
r = hyperexpand(r.subs(t, a*x**b), place=place)

# now substitute back
# Note: we really do want the powers of x to combine.
res += powdenest(fac_*r, polar=True)
```

The selected expansion still has the principal square root. In `sympy/functions/special/hyper.py`, `HyperRep_log2._expr_big` (1085–1087) supplies

```python
if n.is_even:
    return (n - S.Half)*pi*I + log(sqrt(z)/2) + I*asin(1/sqrt(z))
```

For this integral I observed `-I*pi/2 + log(sqrt(x**2)/6) + I*asin(3/sqrt(x**2))` in the branch for `Abs(x**2) > 9` entering line 1740. On return, the log and asin arguments were `x/6` and `3/x`. The condition still includes both signs of real x.

The `polar=True` option explicitly works on the logarithm's Riemann surface. In `sympy/simplify/powsimp.py`, `powdenest` (623–625) does

```python
if polar:
    eq, rep = polarify(eq)
    return unpolarify(powdenest(unpolarify(eq, exponents_only=True)), rep)
```

In `sympy/functions/elementary/complexes.py`, `polarify` (1471–1473) replaces **all** free symbols, including the original integration variable.

```python
reps = {s: Dummy(s.name, polar=True) for s in eq.free_symbols}
eq = eq.subs(reps)
return eq, {r: s for s, r in reps.items()}
```

For a polar base, `Pow._eval_power` in `sympy/core/power.py` (273–274, 346–347) sets `s = 1` and returns `s*Pow(b, e*expt)`. In isolation, `polarify(1/sqrt(x**2))` followed by `unpolarify(..., exponents_only=True)` already gave the reciprocal of the polar dummy. Restoring x cannot recover the principal root. I also ran `powdenest(asin(3/sqrt(x**2)))`, which kept the argument intact, and the polar call, which returned `asin(3/x)`. The error is in applying that polar identity to an ordinary principal value at line 1740.

## Verification

I wrapped the `powdenest` imported by the integrator and captured its input and output only when called by `_meijerint_indefinite_1`. For each I used `piecewise_fold`, applied `unpolarify` to each branch expression, then differentiated and substituted. The outer branch before the call was, up to constants,

```python
sqrt(x**2 - 9) + 3*asin(3/sqrt(x**2))
```

After the call it was

```python
sqrt(x**2 - 9) + 3*asin(3/x) - 3*I*log(x) + 3*I*log(x**2)/2
```

The table gives exact residuals `f - F.diff(x)`. The error is already present before the integrator's later `_clean` step.

| x | Before line 1740 | After line 1740 |
|---|---|---|
| `-4` | 0 | `9*sqrt(7)/14` |
| `-5` | 0 | `9/10` |
| `-4 + I` | 0 | `9*sqrt(2)*(7 + 6*I)/85` |
| `4`, `4 + I`, `-2`, `2` | 0 | 0 |

For real `x < -3`, write `R = sqrt(x**2 - 9)`. Since `sqrt(x**2) = -x`, the original asin term contributes `-9/(x*R)` to the derivative. Together with `x/R` this gives `R/x`. Denesting flips that contribution to `+9/(x*R)`. The logarithm derivatives cancel. The same root choice distinguishes the complex samples, since `sqrt(x**2) = -x` at `-4 + I` and `x` at `4 + I`. The two interior samples use a different branch.

I then temporarily replaced just `asin(3/sqrt(x**2))` by a fresh dummy during that one call and restored it immediately afterward. All ten checks in the unchanged reproducer passed. Masking only `log(sqrt(x**2)/6)` instead left all three nonzero residuals unchanged. This accounts for all five failures. The derivative checks at the three points measure the same error as the numerical difference at −4 and the centered slope there. The latter computes directly from values of F at `-4 ± 10**-10` and gives about −2.362278, independently of symbolic differentiation.

I did not test continuity across the piecewise boundary, values at singularities, or the full complex domain. These experiments concern the returned expression for the unrestricted symbol. With `real=True` I observed a different expansion, already wrong at −4 before this call.

## Related issues

I searched SymPy issue titles, labels, bodies and comments for Meijer G integration, branch and sign errors, `powdenest`, the helper name, references to the linked issues, and patterns such as `acosh`, `asin(1/` and `Abs(x**2)`. I used the following additional experiment to distinguish where signs were lost. At line 1740 only, I temporarily replaced `x**2` and `x**-2` by a fresh dummy and its reciprocal, ran the original polar call and restored the square. For shifted inputs, x here denotes the integrator's local variable. I compared derivatives after the entire integration, using the indicated substitutions only after differentiation.

### Matches

In each row the input to line 1740 contains a principal root in an `acosh` expression and its prefactor. The polar call turns the root into a signed argument, e.g. `sqrt(x**2/a**2)` becomes `x/a`. These terms come from `HyperRep_asin1._expr_big` in `sympy/functions/special/hyper.py` (981–982). The same call loses the same information as for the asin in #30231. Every residual below became zero with the square masked, exactly for the real samples and to within `1e-20` for the complex evaluations.

| Issue and part | Integral tested and options | Sample | Ordinary residual `f - F'` |
|---|---|---|---|
| #23566, remaining case | `1/sqrt(x**2 - 1)`, `meijerg=True` | `x=-2` | `2*sqrt(3)/3` |
| #30234 | `1/(1 + sqrt(1 - x**2))`, `meijerg=True` | `x=-2 + I/10` | `0.0765132 - 1.14897*I` |
| #30236, first case | `x**2/sqrt(a**2 - x**2)`, default | `x=-3, a=2` | `-4*sqrt(5)*I/5` |
| #30430, shifted radical | `1/sqrt((x - I)**2 - 1)`, `meijerg=True` | `x=-2` | `0.804496 - 0.497206*I` |
| #31275 V119 | `x**2*sqrt(5 - x**2)`, default | `x=-3` | `-25*I/8` |
| #31275 V122 | same shifted radical as #30430, default | `x=-1/2` | `0.361579 - 1.361549*I` |

I count the first four as duplicates for the specified parts. Each reports a quadratic radical whose Meijer G antiderivative fails on the negative side of the outer branch. In #30430 the integrator translates the variable before applying exactly the calculation seen in #23566. I count #31275 as sharing the cause because V119 and V122 report regression tests that assert the bad expressions. The tests' expectations are a separate concern.

### Similar reports excluded

- **#30319 item 5** is a particularly close match. I ran all three examples at `-333/64`. Even bypassing polar denesting at line 1740 and returning `unpolarify(fac_*r)` left residuals of about −0.076766, −1.96271 and 53.1356. For the second, `sqrt(x**2 - 1)/x`, tracing `_meijergexpand` in `sympy/simplify/hyperexpand.py` (2433–2439) showed why scaling matters. It selects the second Slater expansion (operation counts 88 and 86), whereas #30231 selects the first (91 and 94). For the unit scale the expression entering line 1740 already has the wrong slope. In its active branch the asin occurs as `asin(sqrt(x**(-2)))/(x*sqrt(x**(-2)))`, unchanged in value by denesting for real x below −1 because asin is odd.
- **#30236, second case**, `1/(x*sqrt(x**2 - a**2))` with positive a, has that same reciprocal pattern. At `a=2, x=-3` its residual stayed −0.298142 with the call bypassed. **#18060** likewise retained the wrong `pi/6` over `(-oo, -2)` and the same derivative error at −2 for unit scale.
- **#20982** and **#22126** passed on master at −2 and `I` respectively. The inputs to line 1740 already contained the appropriate factors `1/x` and `1/x**2`. **#25786** returned the positive Gaussian integral on master. **#29900** already had the wrong leading minus on its hypergeometric expression entering the call for negative x.
- **#30430's other examples** did not supply further matches. The negative-parameter examples related to **#2537** and **#10211** already had inverse cubes of lifted parameters entering the call. The errors for the line-charge integrands at `a=-2, x=1`, the translated nested integral's kernel at `h=-1, x=1`, `erf(x**3)` at `I`, and the shifted power at `b=-2, a=1/2, x=3` survived bypassing it. The forced **#21549** integral still gave `2/5`. **#21166** concerns an unevaluated piece.
- **#29792**, **#30685**, **#31365** and **#23494** retained their reported definite-integral results when I bypassed the call. The Fresnel example in **#25093** never reached it. **#25123** invokes `hyperexpand` directly, outside this integrator. **#23712** reports Risch and manual results, and **#22033** discusses a symmetric primitive from manual integration.
- **#10453** concerns a floating coefficient and preferred forms. Its second radical in comment 174288117 does exhibit this derivative error in an additional test at `x=-3, y=2` (residual `2/sqrt(5)`, zero with the square masked), but the comment asks for a logarithmic form and does not report that failure. I excluded it on that basis. **#4492** originally reports an unevaluated integral, while #31275 V119 explicitly identifies the later wrong branch. **#12667** concerns an additive constant for positive scale, and the negative-scale error I tested survived the bypass.

I did not search mpmath, external links or attachments, reproduce old releases, or exhaustively test every integral in the tracker or the other items in the large audits. I did not establish the earlier cause of each excluded sign error.
