# Why the definite integral takes so long

Both `reported integral` and `coefficient one third` time out because SymPy sends six integrals left over from integration by parts back through its antiderivative search. Four combine tangent and secant with a logarithm involving cosine. For just one of them, `heurisch` expands a polynomial into 11,830 coefficient equations, tries a second candidate, then repeats both computations under equivalent substitutions. The first call to `heurisch` on the original integrand had already finished in about five seconds.

## How the extra integrals arise

Line numbers refer to SymPy `3de2294ddc`. Write `n = 2` or `3` for the divisor of `cos(x)` in the log. For both inputs, `Integral.doit` calls `_eval_integral` to look for an antiderivative before evaluating the endpoints. In `sympy/integrals/integrals.py`, lines 1323–1328 and 1349–1369, the relevant calls are

```python
if conds == 'piecewise':
    h = heurisch_wrapper(g, x, hints=[])
# ...
if h is None and manual is not False:
    try:
        result = manualintegrate(g, x)
        if result is not None and not isinstance(result, Integral):
            if result.has(Integral) and not manual:
                # ...
                new_eval_kwargs = eval_kwargs
                new_eval_kwargs["manual"] = False
                new_eval_kwargs["final"] = False
                result = result.func(*[
                    arg.doit(**new_eval_kwargs) if
                    arg.has(Integral) else arg
                    for arg in result.args
                ]).expand(multinomial=False,
                          log=False,
                          power_exp=False,
                          power_base=False)
```

The partial answer is a sum, so it passes the outer test. The nested calls disable manual integration but still allow `heurisch_wrapper`.

I inspected `integral_steps` for the reported expression. The first parts step integrates `1/cos(x)` to `log(tan(x) + sec(x))`. The second integrates the derivative of the original logarithm back to `log(cos(x) + 2) - log(cos(x) - 2)` up to a constant. In `sympy/integrals/manualintegrate.py`, `parts_rule` checks log counts on the first step (1872–1878), then collects further steps in its loop (1886–1913). The first step has one log before and one after. The later step goes through

```python
result = yield from _parts_rule_gen(next_integrand, symbol)

if result:
    u, dv, v, du, v_step = result
    u *= next_constant
    du *= next_constant
    steps.append((u, dv, v, du, v_step))
```

The resulting derivative of `log(tan(x) + sec(x))` appears as `(tan(x)**2 + tan(x)*sec(x) + 1)/(tan(x) + sec(x))`. This equals `sec(x)` wherever defined, so the two steps have essentially returned to the initial product. The rule tree expands the product into separate terms instead. `DontKnowRule.eval` (652–658) returns `Integral(self.integrand, self.variable)` for unresolved terms.

I called `manualintegrate` directly with a positive dummy variable for both divisors. It finished in 3.3 and 4.4 seconds respectively. Each result contained six distinct integrals, one per sign in each row below, ignoring overall signs.

| Residual integrand | Number |
| --- | ---: |
| `log(1 + sin(x))*sin(x)/(cos(x) ± n)` | 2 |
| `log(cos(x) ± n)*tan(x)**2/(tan(x) + sec(x))` | 2 |
| `log(cos(x) ± n)*tan(x)*sec(x)/(tan(x) + sec(x))` | 2 |

## Cost of the first large residual

I instrumented `sympy/integrals/heurisch.py` in memory with `PYTHONHASHSEED=0`. Both default calls reached the minus sign in the second row after the first sine residual. The stack went from `integrals.py:1363` through another `doit` and `_eval_integral` to line 1328.

In two controls I kept the original `heurisch_wrapper` call and logged all six subsequent calls. When I made the wrapper return `None` for all six, the definite integrals returned unevaluated in 12.5 and 10.1 seconds. When I skipped only the four calls containing `sec`, the totals were 18.2 and 15.0 seconds. Even the two sine terms can therefore put the run near the script's 16-second limit. The much longer delay in the report occurs within the first tangent-squared term.

In `heurisch`, lines 437, 509–510 and 582, the generator set includes derivative components. Here `x`, the log, cosine, sine, tangent and secant all have rational derivatives in these generators. All six stay active as separate polynomial variables despite their trigonometric relations. Lines 666–676 give `A = 1`, `B = 4` and the default degree offset is zero. The executed branch is

```python
monoms = tuple(ordered(itermonomials(active, A + B + degree_offset)))
```

This gives binomial(11, 5) = 462 monomials. Generating them took less than 0.1 seconds for the first large residual with `n = 2`. The expensive work comes in the nested `_integrate` (745–747 and 776–783).

```python
candidate = poly_part/poly_denom + Add(*log_part) + Add(*atan_part)
h = F - _derivation(candidate) / denom
raw_numer = h.as_numer_denom()[0]
# ...
coeff_ring = PolyRing(poly_coeffs, ground)
ring = PolyRing(V, coeff_ring)
try:
    numer = ring.from_expr(raw_numer)
except ValueError:
    raise PolynomialError
solution = solve_lin_sys(numer.coeffs(), coeff_ring, _raw=False)
```

`Add.as_numer_denom` in `sympy/core/add.py:629–646` groups identical denominators with `nd[di].append(ni)`, then multiplies distinct denominators with `Mul(*denoms)`. They can share factors. With C, T and S denoting the cosine, tangent and secant generators, I measured the denominator of the first trial as `(T**2 + 1)*(S + T)**3*(C - 2)**7`. The excess powers also multiply the numerator. `PolyRing._rebuild_expr` in `sympy/polys/rings.py:614–627` expands the products via `return reduce(mul, map(_rebuild, expr.args))` in a ring whose coefficients are themselves polynomials in hundreds of unknowns.

I timed an isolated `heurisch_wrapper(log(cos(x)-2)*tan(x)**2/(tan(x)+sec(x)), x, hints=[])` with a positive dummy. The first trial had 465 coefficient symbols. Conversion took 7.6 seconds and produced 11,830 equations containing 81,400 terms in total. Solving took another 2.6 seconds and returned `None`. As a size control, I formed the numerator of `together(h)` for just this trial. Its denominator was `(T**2 + 1)*(S + T)*(C - 2)**3`. Conversion took 2.0 seconds for 3,374 equations containing 16,100 terms, with the same unsuccessful solve.

### Why this work repeats

In `heurisch.py:539–553` the iterator permutes substitution order by expression type. After a failed solve, lines 799–802 and 815–816 run

```python
solution = _integrate('Q')
if solution is None:
    solution = _integrate()
# ...
if retries >= 0:
    result = heurisch(f, x, mappings=mappings, rewrite=rewrite, hints=hints, retries=retries - 1, unnecessary_permutations=unnecessary_permutations)
```

The second trial includes an arctangent. It also produced 11,830 equations and failed. With the default `retries=3`, the inclusive test permits five accepted mappings. For example, swapping the order of sine and cosine substitutions after replacing the log leaves the polynomial problem unchanged. For the isolated residual I compared the raw numerator, ordered coefficient and generator symbols, and ground domain, reusing the measured solve result for identical inputs. There were two distinct problems followed by four exact repeats of each.

With timings alone and no reuse, the `n = 2` run was still converting the sixth system for this one residual at 100 seconds. For `n = 3` the first two conversions produced 11,830 equations each at 26 and 43 seconds into the run. The 16-second checks therefore expire well before the retries finish. The calls are making progress. I did not run either default integral to completion, time every later residual, or test every generator order. These wall times are indicative and vary with machine load.

## Related issues

I searched the SymPy issue titles, labels and discussion text for the log ratio, references to #30677 and #30869, integration hangs involving trig functions, and mentions of `heurisch` together with manual integration, permutations, monomials or polynomial conversion. I compared the following reports against the specific operations measured above.

* **#30677, duplicate for the follow-up on `50e68debd2`.** The call is identical. I ran it in separate worktrees at the two commits in that issue. At the original `319ea7a618` my 24-second interrupt was still in the manual rule search, consistent with the original traceback. At `50e68debd2`, after the merge of PR #30682, the trace went through the nested `arg.doit` at `integrals.py:1288` to `heurisch_wrapper` at line 1253. It reached the same minus-sign tangent-squared residual, 462 monomials and two successive 11,830-equation systems by 39 seconds. That later report reproduces this bug exactly. I cannot attribute the original pre-merge delay to this stage.
* **#15471, same cause for the direct integral.** I ran `integrate(log(x)*cos(log(x))/x**Rational(3, 4), x)` with the same comparison of numerators and rings. Two mappings produced pairs of unsuccessful systems with 1,953 and 1,086 equations respectively. The next two mappings repeated those pairs in reverse order. Conversion of the first pair alone took about 19 seconds. This shares the expensive identical retries in `heurisch`. They occur on the input itself, without the six residual integrals. I did not run the ODE.
* **#19651, same cause for polynomial expansion.** I traced `integrate((sin(x)**2 + 2*cos(x))*sqrt(3*sin(x)**2 + 1), (x, 0, 2*pi))`. In the first rational trial after the half-angle rewrite, the denominator of `h` contained the factor `1 + tan(x/2)**2` to power 18 counting multiplicity. The same `together(h)` control reduced that power to 6. For the same candidate, `ring.from_expr` went from 10,410 equations in 24.1 seconds to 3,138 in 6.3 seconds. This isolates the same extra work from multiplying overlapping denominators. Here it happens during the original antiderivative search with a radical and 1,001 monomials, independently of the manual integration path.

### Cases excluded

* **#25746 and #30309.** I traced the definite integral of `sin(4*x)/(2-cos(2*x)**2)` and the first example `integrate(1/(1+sin(x)**4), x)` respectively. Their rational half-angle trials reached the solver within 1.2 seconds of starting integration. My 12- and 14-second samples were in conversion with algebraic expressions over `EX` after root splitting. I found no evidence that repeated large rational systems caused those delays. I did not test every power in #30309.
* **#24025 and #15498.** These reports describe blowups while generating monomials. In #24025 the debugger shows degree 18 in eleven generators. Here generation finishes quickly and the delay comes later.
* **#26359 and #26943.** The former concerns spurious answers from substitution order and the latter asks about the semantics of `subs`. In the slow retries here, different orders produce equal systems.
* **#22863, #16217 and #24952.** The discussion in #22863 locates its delay inside manual integration. #16217 concerns `Abs` and `sign`, which current `heurisch` rejects at entry. #24952 describes slow solving over `EX` and order-dependent substitution. None establishes the costly repeated rational conversions seen here.

I did not rerun the cases excluded on tracker evidence alone, search mpmath or separate discussion forums, or check every integration timeout or historical release. The two shared causes above each account for part of the cost. I did not establish that either explains all the runtime of the other issues.
