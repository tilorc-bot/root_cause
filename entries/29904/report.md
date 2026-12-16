The Riccati solver negates an empty list, the factorable hint repeats costly comparisons of quartic roots, and the Lie solver spends its time simplifying a symmetry test that fails.

I traced SymPy at `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. The eight failures fall into the three groups below. Times are wall-clock measurements in this container. I used temporary Python wrappers, sampled stacks every 20 ms of CPU time and interrupted long calls. The timeouts establish where time goes within the limits tested. They do not establish nontermination.

## Five Riccati exceptions

This covers `default`, `rational hint`, `all hints retain the series solution`, `linear forcing` and `quadratic forcing plus one` in the Riccati group.

In `sympy/solvers/ode/single.py:1030`, `RationalRiccati._get_general_solution` calls `solve_riccati(fx, x, b0, b1, b2, gensol=True)`. That routine works in normal form `w' + w**2 = a(x)`. Here `w = y`. In `sympy/solvers/ode/riccati.py:808–850` the zero and constant cases can populate `presol` directly. The rest of the search, including the expansion at infinity, is inside the finite-pole test.

```python
poles = roots(den, x)
poles, muls = list(poles.keys()), list(poles.values())
val_inf = val_at_inf(num, den, x)

if len(poles):
    # ...
    c = construct_c(num, den, x, poles, muls)
    # ...
    d = construct_d(num, den, x, val_inf)
```

For each of `a = x**2`, `x` and `x**2 + 1` I observed `poles == presol == []` at line 824. Direct calls to `solve_riccati(y(x), x, a, S.Zero, S.NegativeOne)` returned `[]`. An empty search result has two different meanings here.

* For `x**2` there is no rational particular solution. Balancing a finite pole in `y' + y**2` forces a simple pole of residue 1. At infinity the polynomial part must be `±x`, so with N finite poles the constant term of the left side is `±(1 + 2*N)`, which cannot vanish. For `x` even the leading degree would require a half-integer power.
* For `x**2 + 1` the finite-pole test skips a genuine solution. Substitution of `y = x` gave residual zero. Passing `[x]` to `get_gen_sol_from_part_sol` produced a family involving `erf(x)` whose residual also simplified to zero.

The exception comes next. In the same file, `get_gen_sol_from_part_sol` (759–760), `solve_riccati` (889–901) and `riccati_inverse_normal` (247) have incompatible representations for failure.

```python
# get_gen_sol_from_part_sol
if len(part_sols) == 0:
    return []

# solve_riccati, in the for-else for gensol=True
part_sols = [expr for expr, _ in sols]
sols = [get_gen_sol_from_part_sol(part_sols, a, x)]
# ...
presol = [Eq(fx, riccati_inverse_normal(y, x, b1, b2, bp).cancel(extension=True)) for y in sols]

# riccati_inverse_normal
return -y/b2 + bp
```

I observed `sols == [[]]` at line 901 for all three forcings. Logging the argument to the inverse transformation on the reported equation showed `y == []` with each of `default`, `1st_rational_riccati` and `all`. Unary minus on that Python list raises the reported `TypeError`. With constant forcing 1 the initial candidates were 1 and −1, and the inverse received an expression.

The first hint for the reported equation is `1st_rational_riccati`. The default call runs just that hint. In `sympy/solvers/ode/ode.py:621–626`, the `all` loop handles only `NotImplementedError` and stores it with `failed_hints[hint] = detail`. In a diagnostic run I had the general-solution helper raise that exception on empty input. It propagated through default and explicit rational calls. The `all` call recorded it under the rational hint and returned the series, which passed `checkodesol`. This isolates why a failed attempt also prevents access to a successful hint.

## Polynomial, default and factorable

`classify_ode` puts `factorable` first. In `sympy/solvers/ode/single.py:868–891`, `Factorable._matches` and `Factorable._get_general_solution` select the factors containing the unknown function and solve each separately.

```python
self.eqs = [fac for fac, m in facs_m if fac.has(f(x))]
# ...
for eq in eqns:
    try:
        sol = dsolve(eq, func(x))
```

The two factors give `y = 0` and `6*x*y + 2*y**2 + (9*x**2 + 8*x*y)*y' = 0`. The original expression is the derivative of `3*x**2*y**3 + 2*x*y**4`. With `1st_exact` and `simplify=False` both forms produced this same first integral. I captured the five candidates entering the outer redundancy check. The last four compared structurally equal to the four explicit `Piecewise` quartic roots from direct `1st_exact`.

The nested and outer calls both run `_helper_simplify` in `sympy/solvers/ode/ode.py:698–701`. It calls `_remove_redundant_solutions` (2734–2742), which tries both directions of `_is_special_case_of` (2778–2805).

```python
rv = _remove_redundant_solutions(eq, rv, order, func.args[0])
# ...
if is_special_case_of(soln1, soln2):
    break
elif is_special_case_of(soln2, soln1):
    unique_solns.remove(soln2)
# ...
constants2 = soln2.free_symbols.difference(eq.free_symbols)
# ...
constant_solns = solve(eqns, constants2)
```

The inner call made 12 directed comparisons between four roots. At 9.25 s in the explicit factorable run the outer call began comparing the first root against zero. Zero has no arbitrary constants. In isolation I saw `solve` receive an empty set of unknowns. With no matching symbol, `solve` reaches `if fi.is_constant():` in `sympy/solvers/solvers.py:1089–1100`. In `sympy/core/expr.py:775–777`, `Expr.is_constant` executes `deriv = expr.diff(w)` and `deriv = deriv.simplify()`. At 15 s this single comparison was still simplifying a derivative with 811 operations, deep in polynomial cancellation. The reverse comparison had `{C1}` and took 7 s on its own.

In a 25 s default run, about 60% of the samples were in the outer comparison and 33% in the inner comparisons. Bypassing just the five-candidate pass returned the candidates in 13.9 s for default and 9.3 s for factorable. Skipping only comparisons against zero still took 18.7 and 16.8 s respectively because the other 12 comparisons ran again. Bypassing all pair comparisons took 1.1 s for default. These experiments measure the work of filtering, without assuming all five candidates are distinct.

## Square root, solve with lie_group

The original equation has only the `lie_group` hint. With `t = sqrt(x)` on the positive real axis the first hint becomes `1st_exact`, so the transformed control avoids the symmetry search.

In `sympy/solvers/ode/lie_group.py:42–51,156–159`, `_ode_lie_group` tries the heuristics sequentially. The first four returned no solution. The fifth, `abaco2_unique_general`, precedes `linear`. For the slope `h = (y + sqrt(x))**2/(2*x*(y + 2*sqrt(x)))`, `lie_heuristic_abaco2_unique_general` builds products of repeated partial derivatives. The relevant lines are 922–934 and 954–959.

```python
A = hx.diff(y)
B = hy.diff(y) + hy**2
C = hx.diff(x) - hx**2
# ...
D = simplify(2*Axy + hx*Ay - Ax*hy + (hx*hy + 2*A)*A)*A - 3*Ax*Ay
# ...
else:
    E1 = simplify((2*Ayy + (2*B - hy**2)*A)*A - 3*Ay**2)
    if E1:
        E2 = simplify(
            4*A**3*D - D**2 + E1*((2*Axx - (hx**2 + 2*C)*A)*A - 3*Ax**2))
        if not E2:
```

I logged the three inputs to `simplify` in that branch. They had 660, 408 and 1,775 operations respectively. In one run the last call began at 6.86 s. In a 25 s profile it accounted for 76% of samples. The expression for `E2` evaluates to `5870975/1033121304` at `x = y = 1`, so the required identity already fails at a regular point. In a separate run omitting only this heuristic from the sequence, `linear` returned both branches in 1.14 s overall. Both `sqrt(x)*(-2 ± sqrt(C1 + log(x)))` passed `checkodesol` on the original equation.

### Where cancellation spends time

All three slow calls reach `_e = cancel(expr)` in `sympy/simplify/simplify.py:686`. In `sympy/polys/polytools.py:7849,7879`, `cancel` first constructs the polynomial pair and then cancels it.

```python
R, (F, G) = sring((p, q), *gens, **args)
# ...
c, (P, Q) = 1, F.cancel(G)
```

* **Expansion.** For `E2`, the conversion alone took 11.2 s. In `sympy/polys/polyutils.py:384`, `_parallel_dict_from_expr` executes `exprs = [ expr.expand() for expr in exprs ]`. In `sympy/core/mul.py:957–958`, `Mul._expandsums` builds `terms = [Mul(a, b) for a in left for b in right]` before `added = Add(*terms)` combines them. Counting these products gave 83,206 pairs for just 152 numerator and 42 denominator terms. As a cross-check I evaluated the pair in a sparse polynomial ring with `x = z**2` and positive `z` in 0.03 s. The resulting polynomials agreed exactly after making that substitution in the ordinary conversion too.
* **Integer growth.** The ordinary conversion treats `x`, the dummy dependent variable and `sqrt(x)` as three generators. I saw powers as high as 617 of the last generator. In `sympy/polys/heuristicgcd.py:102–114,120–133`, `smp_heugcd` chooses an evaluation point from coefficient sizes at each level. The substitutions raise that point to the monomial exponents (`new_coeff *= value**exp` in `sympy/polys/sparsetools.py:564`). This can make the next evaluation point much larger again.

```python
ff = smp_subs_drop(f, {0: x}, n, ZZ)
gg = smp_subs_drop(g, {0: x}, n, ZZ)
if ff and gg:
    h0, cff0, cfg0 = smp_heugcd(ff, gg, n - 1, order)
```

I recorded evaluation points of 39, 11,814 and 460,672 bits down one recursion for `E2`. For the isolated quartic-root comparison a 17-generator GCD reached coefficients over 570,000 bits. To test the contribution of this growth I captured the first input pair in each run whose recursion crossed 300,000 coefficient bits. I replayed the same pair with the original routine and with a diagnostic copy using 31 as the initial point at each level. The Lie pair took over 7 s versus 0.016 s, and the quartic pair 4.2 s versus 0.059 s. This measures individual GCDs only. I did not assess the correctness or suitability of that experimental choice in general.

## Related issues

I searched the SymPy tracker text, including comments, for the unary-minus exception, Riccati spellings, fragments of the equations, the solver and redundancy-check function names, Lie heuristics, ODE timeouts, `heugcd` and slow cancellation. I distinguished repeated crashes from overlaps in one expensive computation.

### Duplicates of the Riccati exception

* **#19183, comment 990803909.** I ran `dsolve` for `y' = 1 + x*y - y**2`. Its normal form has `a = x**2/4 + 1/2`. I observed no finite poles, then `sols == [[]]` and the identical unary-minus error. The last comment reports that crash. The broader question asks for a closed form. I verified directly that `y = x` solves this equation.
* **#31017, section 3.** For `y' = x**2 - 5 - y**2`, I got `[]` from the particular-solution call, then `[[]]` at the inverse transformation and the same `TypeError` from `dsolve`. I verified that `-x + 4*x/(2*x**2 - 1)` gives zero residual by rational cancellation. The duplicate scope is the explicitly reported crash. The separate missed particular solution shares the finite-pole test with the quadratic-plus-one check. In both this example and #19183, a rational solution exists even though the search returned none.

### Shared work responsible for slow calls

* **#24955, first traceback.** I ran `dsolve` on `x**2*y' - y**2*y' + 2*x*y = 0`. The three cubic radical branches were ready at 0.64 s. Six directed `_is_special_case_of` comparisons took the total to 9.03 s. Suppressing those comparisons returned all three in 0.64 s. This shares the expensive attempt to solve for constants between radical branches. On master the returned list contains no separate zero branch and filtering runs once.
* **#24537, circuit expression.** I reconstructed the arithmetic expression in the body and called `cancel`. At 21 s it was still in `sring` → `_parallel_dict_from_expr` → `Mul._expandsums`. A separate counter stopped just before one multiplication of 765 by 5,140 summands. This shares the eager Cartesian product during conversion encountered for `E2`. The issue starts from a multivariate rational expression and does not involve symmetry testing. I did not reach its GCD.
* **#20874, comment 772914993.** I computed `p.gcd(p + 1)` for the square of the sum of 50 generators over the rationals. Inside `smp_heugcd` the coefficient lengths approximately doubled per substitution, reaching 794,914 bits with 33 generators still present. I interrupted the next level. Replaying the captured pair as above took over 7 s with the original evaluation points and 1.19 s in the diagnostic run.
* **#21694, the three simultaneous equations.** I reconstructed the three linear equations, expanded them and called `solve` for `A_mn, B_mn, C_mn`. At 15 s it was in the same recursive GCD during cancellation, with coefficients reaching 623,289 bits. The captured 11-generator pair took over 7 s versus 0.012 s in the same replay. Both this case and #20874 share the measured coefficient growth, independently of the ODE operations that trigger it here.

### Candidates excluded

* **#25819** has a finite pole at zero. Replaying it raised `ValueError` after the necessary-conditions test in `solve_riccati` at `riccati.py:827`, before general-solution construction. **#21503** reduced to `a = -1` and gave two particular solutions and a general solution in my run. **#23387** uses undefined coefficient functions and fails hint matching. **#22294** and **#22462** concern Bernoulli recognition. The slow example in #22462 involves solving a logarithmic relation for the dependent variable.
* **#29827** concerns losing solutions when imposing initial conditions. None of the failing calls has initial conditions. **#5334** concerns hint ordering. **#5348**, **#5349** and **#14141** request other Riccati methods or special cases. **#12271** needs order reduction and **#12889** disputes the form of a returned solution. **#15996** and **#31286 E6** concern undetermined coefficients, **#31286 E7** a different special Riccati solver.
* **#20179** fails in factor matching. **#4864** and **#6950** concern classification or substitution, and **#6247** and **#6248** concern arbitrary constants and logarithm combination in homogeneous equations. **#10043** and **#15410** show an older assertion about the number of constants. **#10924** shows an index error, **#19362** a coercion failure, **#19962**, **#25776** and **#25820** invalid solution objects, and **#24650** incompatible Boolean and real symbol uses. Their reports do not establish the costly radical comparisons seen here.
* **#16387** and the linked hang in **#17322** concern solving a characteristic PDE. **#24957** and **#25773** reach coordinate inversion after finding a symmetry. I also replayed #24957 and obtained two branches in 0.4 s. **#30644** reports exceptions including a membership test on `etaval` later in the heuristic. **#11131**, **#18454** and **#24956** concern integration, and **#24546** concerns a forced integral hint with distributions.
* **#23131**'s 100-variable sum and its square took 2.6 s with coefficient sizes at most 322 bits in my trace. **#23605**'s integral completed in about 2 s without reproducing the reported stall. **#23479** reports exhaustion of GCD attempts. **#20874** is linked only for the specific timing above. Its broader request concerns a sparse polynomial remainder sequence algorithm. The use of polynomial GCD alone was insufficient evidence of the same slowdown.

I did not run every search hit, reproduce historical versions, inspect external attachments or search unreported cases in the linked ODE database. I restricted the comparison to SymPy issues, excluding pull requests, discussions and mpmath. I did not test the proposed new solvers or infer a general ordering of hints from these examples.
