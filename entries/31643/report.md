The default method factors polynomials for all pairwise sums of conjugates, even when the terms belong to the same small number field. With `compose=False`, a separate input scan rejects the trigonometric functions before it calls `groebner`.

I traced SymPy at `3de2294ddc` with the Python ground types. Sum numbers follow the table in #31643.

## Six timeouts in the default method

These are `sum 1: default` through `sum 5: default` and `sign change: sum 4 with positive last sine`. The sign change makes the sum nonzero. Both versions of sum 4 spend the entire four-second budget on a **partial sum**, before the tangent enters the calculation.

In `sympy/polys/numberfields/minpoly.py`, the trigonometric terms exclude the shortcut for sums of surds. `_minpoly_compose` passes `*ex.args` to `_minpoly_add` (584–585). This is SymPy's internal order. At 373–377, `_minpoly_add` carries forward one polynomial for the running sum.

```python
    mp = _minpoly_op_algebraic_element(Add, a[0], a[1], x, dom)
    p = a[0] + a[1]
    for px in a[2:]:
        mp = _minpoly_op_algebraic_element(Add, p, px, x, dom, mp1=mp)
        p = p + px
```

For addition over `QQ`, `_minpoly_op_algebraic_element` takes these steps (278–279 and 288–291, omitting the degree-one check).

```python
        r = rs_compose_add(p1, p2)
        r = expr_from_dict(r.as_expr_dict(), x)
```

```python
    r = Poly(r, x, domain=dom)
    _, factors = r.factor_list()
    res = _choose_factor(factors, x, op(ex1, ex2), dom)
    return res.as_expr()
```

`sympy/polys/ring_series.py`, `rs_compose_add` (1899 and 1923), specifies the product and the series precision.

```python
    compute the composed sum ``prod(p2(x - beta) for beta root of p1)``
```

```python
    prec = p1.degree()*p2.degree() + 1
```

For degrees *d* and *e* this gives *de* roots counting multiplicity. In a common field, a conjugate of the actual sum uses **one embedding applied to both terms**. Pairing roots independently includes incompatible choices. The two input polynomials alone have lost that relationship. The original expressions come back into play for factor selection only after the complete factorization.

### Measurements

I wrapped the composition, factorization and selection calls to record their inputs, degrees and elapsed times. I also sampled the stack every 50 ms in runs limited to 45 seconds per process. These are the expensive additions observed before stopping. Each row gives the last term included at that step, in internal order.

| Check | Term added | Degrees in → degree factored | Degree needed | Degree entering Zassenhaus |
|---|---|---:|---:|---:|
| Sum 1 | `-4*sin(8*pi/33)` | 20 × 20 → 400 | 10 | 380 |
| Sum 2 | `4*sin(2*pi/11)` | 20 × 10 → 200 | 20 | 200 |
| Sum 2, next step | `4*sin(4*pi/33)` | 20 × 20 → 400 | 20 | 380 |
| Sum 3 | `4*sin(2*pi/33)` | 20 × 20 → 400 | 20 | 292 |
| Sum 4 | `-4*sin(16*pi/35)` | 24 × 24 → 576 | 24 | 422 |
| Sum 5 | `2*sin(5*pi/84)` | 12 × 24 → 288 | 24 | 288 |
| Sign change | `4*sin(12*pi/35)` | 24 × 24 → 576 | 24 | 422 |

I checked the “degree needed” column separately. I intercepted each `r` before factoring and represented the corresponding partial sum in `QQ[z]/(Φ_{2n})` with `z = exp(i*pi/n)`. I used cosine as half the sum of opposite powers, complementary angles for sine, and modular inverses for quotients. For √2 and √3 I used twice a cosine. For primes q = 7 and 11 I used the imaginary part of the quadratic Gauss sum, summing sin(2πk/q) weighted by the Legendre symbol (k/q) for 1 ≤ k < q. I checked the embedding numerically. The first rational linear dependence among the powers of the partial sum gave its minimal polynomial. **Each divided the captured polynomial with zero remainder.** For instance, the sum 1 prefix equals `-4*sin(2*pi/11)`, the negative of its only remaining term.

The time is largely in `r.factor_list()`. In `sympy/polys/factortools.py`, `dup_zz_factor` takes `g = dup_sqf_part(g, K)` (721) and calls `H = dup_zz_zassenhaus(g, K)` (728). The latter factors modulo primes, lifts the factors and tries combinations (377, 387, 394–395).

```python
        fsqfx = gf_factor_sqf(F, px, K)[1]
```

```python
    g = dup_zz_hensel_lift(p, f, modular, l, K)
```

```python
    while 2*s <= len(T):
        for S in subsets(sorted_T, s):
```

* Sum 1 took 0.39 s to form the degree-400 polynomial. Factorization began at 0.65 s. At 9.1 s it began lifting 38 factors modulo 13 and was still lifting at 44 s.
* For sum 2 the degree-200 composition took 0.07 s, factoring took 6.18 s and choosing among ten degree-20 factors took 0.03 s. The next factorization was still lifting when stopped. Sums 3 and 5 reached subset recombination. Sum 4 and its sign change were still lifting 37 factors each. Sum 5 had yet to process the sine quotient.
* The short sum composed two pairs of cubics, factored degree nine each time and returned `x` in 0.07 s. The equivalent single sine in the sign-change control gave degree 24 in 0.05 s. Neither zero as the answer nor an individual high-denominator sine explains the delay.

## Seven exceptions with compose=False

These are the five numbered `compose=False` checks and both `short sum` checks with that option. In `sympy/polys/numberfields/minpoly.py`, `minimal_polynomial` calls `_minpoly_groebner` at 733. That method has to translate the expression into polynomial equations first (888–891).

```python
        if res is None:
            bus = bottom_up_scan(ex)
            F = [x - bus] + list(mapping.values())
            G = groebner(F, list(symbols.values()) + [x], order='lex')
```

The nested `bottom_up_scan` (794–843) handles rationals, the imaginary unit, sums, products, rational powers, conjugates and explicit `AlgebraicNumber` objects. Its last branch and fallback are

```python
        elif ex.is_AlgebraicNumber:
            if ex not in mapping:
                return update_mapping(ex, ex.minpoly_of_element())
            else:
                return symbols[ex]

        raise NotAlgebraic("%s does not seem to be an algebraic number" % ex)
```

An ordinary `sin` or `cos` with `is_algebraic == True` is still a function application. It fails this type test and has no branch of its own. For the negative power in sum 1, line 809 recursively calls `_minpoly_groebner(ex.base, x, cls)` on the cosine.

I recorded calls and the innermost traceback frame. All seven raised at line 843 with zero calls to `groebner` or `_minpoly_compose`. In order, the rejected expressions were `cos(23*pi/66)`, `sin(pi/33)`, `sin(10*pi/33)`, `sin(8*pi/35)`, `sin(5*pi/28)`, `sin(7*pi/18)` and `sin(pi/18)`. Each had `is_algebraic == True`.

As a controlled change of representation, I wrapped the three sines of the short sum individually in `AlgebraicNumber` before tracing the same call. It reached `groebner` and returned `x`. The default method also returned `x` on the raw sum and `8*x**3 - 6*x + 1` on the isolated sine. The passing `cot(3*pi/10)` control had already evaluated to `sqrt(5 - 2*sqrt(5))` before either method ran.

The original reciprocal examples are separate historical failures. On 1.14.0 and `4cecfa416` I saw the default calls reject all three at π/7 while the explicit quotients worked. At `4cecfa416` the dispatch in `_minpoly_compose` went straight from `tan` to `exp` (627–630). Master has explicit `sec`, `csc` and `cot` cases at 629–634 and passes those checks.

## Related issues

I searched SymPy issue titles, bodies and comments for minimal polynomial names, the input scan and composition routines, `NotAlgebraic`, factorization routines, timing complaints and specific angles. I compared the operations and intermediate degrees, or the exact failing frame. The links below apply only to the specified parts.

* **#8349, duplicate of the slow sums** — I ran the sum in comment 60989070 involving `sin(17*pi/45)`, `cos(19*pi/90)` and `tan(19*pi/90)`. It has `is_algebraic == True` on master and reduces to zero modulo Φ₁₈₀. After an expensive product, the same 24 × 24 addition reached degree 576 and was still factoring at the 40 s limit. This is another short zero sum at a common angle denominator. The opening assumptions question is separate.
* **#19195, #22400 and #21528, same cause with radicals** — In #19195 I ran the posted string containing fifth and tenth roots of 2. The final 10 × 20 addition spent 2.29 of 2.76 s factoring, keeping degree 40 and discarding degree 160. In #22400 the expanded cube-root sum combined degrees 27 and 6, then tried to recombine 36 modular factors of the degree-108 square-free part. The equivalent exponential form returned degree 27 in 0.15 s. In #21528 the original `simplify(Eq(...))` now returned quickly. Running the isolated complex sum from comment 849535813 still combined degrees 32 and 2 and was searching subsets of 32 modular factors at interruption. In all three cases the operands share radicals. Treating their conjugates independently creates the extra factors.
* **#21430, same cause for the quotient in comment 832258663** — Direct `tan(13*pi/45)` now gave degree 24 in 0.05 s. Its sine-over-cosine form used the multiplication resultant at line 276, then the same line 289 spent 17 s factoring degree 288 into twelve degree-24 factors. This is the analogous loss of dependence under multiplication. The historical missing tangent case was in the default dispatch.
* **#25241, same cause within a solver** — I ran `solveset(Eq(-2*x**4 + 2*x**2 + 3*x, 1))`. The stack went through domain checks and assumptions into `_minpoly_add`. In 35 s I recorded 38 completed degree-72 and seven degree-144 factorizations taking about 16.6 s together. On the isolated radical substitution from comment 1593351842, 12 × 6 repeatedly collapsed to degree 12 or 6 and the final 12 × 12 collapsed to degree 1. Repeated implicit calls amplify the same cost.
* **#5888 and #23677, same scan failure on other algebraic objects** — The old traceback in #5888 shows the same `bottom_up_scan` fallback for `exp(I*pi/8)`. Master returns `x**8 + 1` by default but still raises at 843 with `compose=False`. In #23677 I tested the thread's `r1**2*r2` using roots 0 and 1 of its cubic beginning `4000000*x**3`. As described in comment 1165593239, the scan rejected the first raw `CRootOf` at 843. Wrapping both roots gave the same sextic as the default method. Both cases lose access to a defining polynomial available to composition. They concern different expression classes. The opening factor-selection error in #23677 is separate.

### Candidates excluded

* #14494 concerns irreducibility over a specified extension field. I reproduced the quadratic for `exp(I*pi/3)` over `QQ.algebraic_field(sqrt(3)*I)`. All the present slow calls use `QQ`.
* #21761 and #8352 concern default dispatch for tangent and `exp_polar`. I saw the former factor successfully and the latter fail in `_minpoly_compose`. #8353 instead failed in `_separate_sq`. #22605 was a sign error in a single cosine polynomial.
* #19760 and #22559 mishandled powers in equations already being constructed. Their examples returned the correct quartic and `x**2 - 8` respectively here. #5934 and #5986 reached `groebner` with invalid polynomial input. #5994 concerned the cost of computing a basis.
* #6868 and #8354 returned in under 0.3 s here, with a degree-16 shift and cancellation on expansion respectively. #7113 finished in 0.15 s without any degree-50-or-larger `Poly.factor_list` call. I found no evidence for the same bottleneck in those historical hangs.
* #5461 concerns numerical evaluation. Its quartic substitution reached degree 144, but my run returned `x` in 1.88 s and sampled factor selection more often than factorization. #19732, #14831 and #20749 concern incorrect or expensive factor selection. #21445 has a large denominator in a single exponential. #29180 gets high degrees from rationalizing floats. #23174 concerns splitting modulo two, while these Zassenhaus runs used odd primes.
* #31498 reaches integer factorization during root isolation for a cubic, without any composed sum. #23007 and #23163 mention successful trigonometric minimal polynomials in solver discussions. #20617 concerns domain construction for complex exponentials.
* #23018 questions calling `minpoly` from assumptions. #22852 concerns constructing a primitive element for many surds. #18907 and #15238 request new operations. None identifies a further instance of either failure here.

## Limits

The six default timeouts measure delays. I stopped those runs before completion, so I have no final results from them or evidence of nontermination. Timings include instrumentation and some runs shared CPU time. I did not test other arithmetic backends, run the large sums with wrapped terms, or benchmark the reporter's machine or external code. I did not search mpmath, discussions or external links, reproduce every historical environment, or exhaustively check callers whose reports omit the relevant operations.
