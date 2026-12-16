Both `trig sum: minpoly at 38 degrees` and `trig sum: minpoly at 34 degrees` time out because SymPy combines conjugates of algebraically dependent operands independently. It constructs and factors a degree-576 polynomial for a product of degree 12, then another of degree 576 for a partial sum of degree 24. The full sum is zero. The costly operations occur before the last term enters the sum.

## Where the degree grows

On master `3de2294ddc`, `minpoly` calls `minimal_polynomial` in `sympy/polys/numberfields/minpoly.py` (905–907). For these numbers the default path takes `ex = _mexpand(ex, recursive=True)` (702), then `result = _minpoly_compose(ex, x, domain)` (723) over `QQ`. I checked that expansion leaves all four terms in place and that both expressions have `is_algebraic == True`. The branch at line 704 tests `expr.is_AlgebraicNumber`, a class flag distinct from the assumption in the report.

Write `a = b + pi/6`. In both runs `_minpoly_add` (373–378) combined the terms in this order.

1. `-3*sqrt(3)`
2. `4*sqrt(3)*cos(b)**2`
3. `-2*sqrt(3)*sin(a)*cos(b)`
4. `6*sin(a)*cos(b)*tan(b)`

The loop passes the minimal polynomial of the running sum into the next operation.

```python
for px in a[2:]:
    mp = _minpoly_op_algebraic_element(Add, p, px, x, dom, mp1=mp)
    p = p + px
```

For term 3, `_minpoly_compose` separates the radical coefficient and calls `mp1 = minimal_polynomial(ex1, x)` (617) on the remaining product. This goes through `_minpoly_mul` (385) with `cos(b)` and `sin(a)`. In `_minpoly_op_algebraic_element` (251–278) the two operands get separate polynomials. For a product, `mp1a = _muly(mp1, x, y)` forms `y**d * mp1(x/y)` for degree `d`. The two operations then follow these branches.

```python
if op is Mul or dom != QQ:
    r = resultant(mp1a, mp2, gens=[y, x])
else:
    r = rs_compose_add(p1, p2)
    r = expr_from_dict(r.as_expr_dict(), x)
```

The resultant includes every pairwise product of roots, counting multiplicities. Likewise `rs_compose_add` forms all pairwise sums (see `sympy/polys/ring_series.py`, 1897–1900 and 1923, `prec = p1.degree()*p2.degree() + 1`). Only after constructing the full polynomial does SymPy identify the factor for the actual operands (288–291).

```python
r = Poly(r, x, domain=dom)
_, factors = r.factor_list()
res = _choose_factor(factors, x, op(ex1, ex2), dom)
return res.as_expr()
```

For 38° and 34°, both trig values are cosines of multiples of 2°, since `sin(a) = cos(pi/3 - b)`. They and `sqrt(3) = 2*cos(pi/6)` lie in the real subfield of the 180th cyclotomic field, of degree `phi(180)/2 = 24`. A field embedding moves the operands together. The 576 independent pairings include many that no single embedding gives.

## Measurements and isolation

I wrapped the operations above, `Poly.factor_list` and `_choose_factor` to log arguments, degrees and elapsed times, and sampled the stack once a second. These are wall times on the Python ground types backend. They varied with load.

* **First product.** Calling `minpoly` separately on `cos(b)` and `sin(a)` at both angles gave the same degree-24 polynomial all four times. In paired runs the 15-second samples for both were inside the resultant at line 276. I also ran that elimination alone. In `sympy/polys/euclidtools.py`, `dmp_inner_subresultants` computes `h = dmp_prem(f, g, u, K)` before `h = [ dmp_quo(ch, b, v, K) for ch in h ]` (531–532). Logging those raw pseudo-remainders showed the degree in `y` falling by two at a time while the degree in `x` reached 1692 and integer coefficients reached 4264 bits before division.
* **Longer 38° run.** The product resultant took 9.6 s and factoring it took 10.1 s. At 15 s this run was already factoring. Of 14 distinct factors, selection took about 0.04 s and returned one of degree 12. Multiplication by `-2*sqrt(3)` gave degree 24. The sum of terms 1 and 2 also had degree 24. Adding term 3 produced a square-free degree-576 polynomial. Factorization began at 22.3 s and was still running when I stopped at 140 s. Samples showed modular factorization and then Hensel lifting in `sympy/polys/factortools.py`, `dup_zz_zassenhaus` (377, 387, `g = dup_zz_hensel_lift(p, f, modular, l, K)`).
* **Separating the two costs.** For each angle I computed the product polynomial independently using `sin(a)*cos(b) = 1/4 + cos(2*b - pi/3)/2`. This took under half a second and matched the selected degree-12 factor exactly. Supplying just that polynomial in the product call left both runs presenting the very same degree-576 sum polynomial to `factor_list`. The sum of the first three terms equals `-6*sin(a)*sin(b) = 3*cos(2*b + pi/6) - 3*sqrt(3)/2`. Computing their polynomials in the latter form took under a second each. Both degree-24 polynomials divided the composed sum polynomial with zero remainder. Term 4 cancels this partial sum exactly.
* **40° control.** The two trig polynomials had degree 3 each. The product went from degree 9 to 3 and the two later additions each reached only 36. The full call returned `x` in 0.19 s.

These measurements establish a performance problem. I didn't determine eventual completion time or output for either full failing call, test other arithmetic backends or measure the Gröbner basis method.

## Related issues

I searched SymPy issue bodies and comments for `minpoly`, minimal polynomial variants, the trig arguments, resultants and the composition and subresultant function names. I traced the computations below using the same degree and timing probes. All links concern the `minpoly` example in comment 60989070.

**Duplicate — #31643, the five slow zero tests.** I ran the five table rows in order. Each was still factoring a composed sum at 12 s, of degree 400, 200, 400, 576 and 288 respectively. I verified all five zeros independently by expressing the trig values as roots of unity and reducing the numerators modulo the cyclotomic polynomials of orders 132, 132, 132, 140 and 168. Each denominator was coprime to the modulus. The real field degrees are only 20, 20, 20, 24 and 24. These are the same slow zero tests on short sums of related rational-angle trig values. The separate reciprocal-function exceptions concern function support.

**Shared cause.** In each example below the same binary composition builds a larger polynomial than the shared algebraic data require. The inputs or symptoms differ enough that resolving the trig zero tests alone would leave those reports open.

* **#21430, comment 832258663.** For `t = 13*pi/45`, `minpoly(sin(t)/cos(t))` combined degrees 12 and 24 by the product resultant and was factoring degree 288 at 14 s. Direct `tan(t)` gave degree 24 in 0.05 s. This is a single nonzero quotient. The original `NotAlgebraic` exception is separate.
* **#8354.** I ran the reported radical zero on `3d29ad9997`, before the numeric expansion change, with compatibility aliases for removed Python APIs. Two degree-108 additions spent about 17 s total factoring before the call returned `x`. On master expansion alone gave zero. Bypassing just that expansion for the input reproduced both degree-108 steps on master.
* **#19195.** The reported nested radical sum shares powers of the tenth root of 2. Adding degrees 10 and 20 spent 2.3 of 2.8 s factoring degree 200 into degrees 40 and 160, retaining 40. This is a measurable slowdown on a nonzero number.
* **#21528, comment 849535813.** I ran the isolated `minpoly(e)` from the equality test. The last addition pairs a degree-32 sum already involving `I` and `sqrt(2)` with `-sqrt(2)*I`. Factoring degree 64 was still running at 14 s. The five square roots (including `I`) generate a field of degree at most 32. I didn't retrace the outer `simplify` call.
* **#22400.** The reported sum splits the coefficient of the cube root of 5 across two terms. The last addition combined degrees 27 and 6 and was still factoring degree 162 at 14 s. Writing the same coefficient as `exp(2*pi*I/3)` kept the terms together and gave degree 27 in 0.23 s.
* **#23677, comment 1165696018.** The rational expression in two cubic roots lies in a field of degree at most 9. Repeated degree-27 additions selected degree 9. A subsequent 9-by-9 addition was still factoring degree 81 at 16 s. This concerns the slow example only. The opening report describes incorrect factor selection.
* **#5461, comment 6765628803.** For `f = x**4 - 3*x + 4` I ran `minpoly(f.subs(x, solve(f)[0]))`. Repeated operations on related radicals culminated in a degree-144 sum from two degree-12 operands, with `x` of multiplicity 12. Factoring and choosing at that step took 0.76 s of the 2.5 s run. This covers the slow exact check only. The main report concerns numerical evaluation.

**Other candidates.** #5994 is a precedent for treating a stall as a bug, but the reported computation used Gröbner bases. Its input returned `8000*x**2 - 1` here in 0.41 s. #5934 and #5986 also describe failures on the older Gröbner path. In #6868 the top-level rational shift combines degrees 1 and 16 without degree inflation and finished in 0.32 s. #7113 returned degree 109 directly in 0.014 s without a costly binary composition. I found no evidence tying those historical stalls to this mechanism. #14494 concerns the ground domain, #19732 ambiguity in factor selection, #20749 primitive element construction, and #23018 whether assumptions should call `minpoly`. None establishes this excess work on dependent operands.

I didn't systematically search mpmath, discussions, pull requests or reports of slow callers that never mention these polynomial operations. Apart from #8354 I didn't rerun historical versions for the comparisons. I didn't time the interrupted related cases to completion.
