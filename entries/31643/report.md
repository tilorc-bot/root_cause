# SymPy #31643 — two failures in minimal_polynomial

On `3de2294ddc` with Python ground types, six checks time out while factoring polynomials for **partial sums**. Six more raise `NotAlgebraic` while converting the input to polynomial equations, before any Gröbner basis is computed. The default `sec`, `csc` and `cot` checks already pass on this commit.

## Default method — factoring sums of independently chosen conjugates

The five `sum` checks without a suffix and `70 sign flip full sum` hit the same bottleneck. In `sympy/polys/numberfields/minpoly.py`, `_minpoly_compose` passes `*ex.args` to `_minpoly_add` (584–585). The latter works in SymPy's argument order (373–377).

```python
mp = _minpoly_op_algebraic_element(Add, a[0], a[1], x, dom)
p = a[0] + a[1]
for px in a[2:]:
    mp = _minpoly_op_algebraic_element(Add, p, px, x, dom, mp1=mp)
    p = p + px
```

In `_minpoly_op_algebraic_element` (275–279, 288–290) the relevant calls are

```python
if op is Mul or dom != QQ:
    r = resultant(mp1a, mp2, gens=[y, x])
else:
    r = rs_compose_add(p1, p2)
    r = expr_from_dict(r.as_expr_dict(), x)
# ... degree checks ...
r = Poly(r, x, domain=dom)
_, factors = r.factor_list()
res = _choose_factor(factors, x, op(ex1, ex2), dom)
```

Over QQ, `rs_compose_add` forms the polynomial whose roots are **all pairs** of conjugates added together. Its docstring in `sympy/polys/ring_series.py` (1899) gives `prod(p2(x - beta) for beta root of p1)`. Thus degrees d and e give degree d × e, counting multiplicity. The two individual minimal polynomials retain no information about which conjugates come from the **same** embedding of the common field. For these inputs a single choice of the image of a root of unity determines both operands. Most pairings are redundant or give different algebraic numbers. SymPy factors the full polynomial before selecting the factor for the actual sum, and repeats this at each addition.

### Measurements

I timed `rs_compose_add` and `Poly.factor_list` with wrappers, logging the operands and degrees from the caller, and sampled the Python stack every 50 ms for up to 12 s per input. The table shows the first expensive addition. The last column is the degree of that partial sum, **before** the remaining terms are added.

| Check | Term being added | Degrees → degree sent to factor_list | Time to reach factor_list | Actual degree |
|---|---|---|---:|---:|
| sum 66 reciprocal cos | `-4*sin(8*pi/33)` | 20 × 20 → 400 | 0.66 s | 10 |
| sum 66 tan 1 | `4*sin(2*pi/11)` | 20 × 10 → 200 | 0.19 s | 20 |
| sum 66 tan 7 | `4*sin(2*pi/33)` | 20 × 20 → 400 | 0.59 s | 20 |
| sum 70 tan 9 | `-4*sin(16*pi/35)` | 24 × 24 → 576 | 1.63 s | 24 |
| sum 84 sine ratio | `2*sin(5*pi/84)` | 12 × 24 → 288 | 0.32 s | 24 |
| 70 sign flip full sum | `4*sin(12*pi/35)` | 24 × 24 → 576 | 1.46 s | 24 |

For example, in the first row the only term still to come is `4*sin(2*pi/11)`. The partial sum equals its negative. In the second row the degree-200 factorization took 6.26 s, returned ten degree-20 factors and was followed by a degree-400 factorization. The other five rows were still in the displayed factorization at 12 s. All six therefore exceed the script's 4 s limit before reaching the final addition.

The samples led through `dup_zz_factor` in `sympy/polys/factortools.py` (721–728), which takes `g = dup_sqf_part(g, K)` and here calls `H = dup_zz_zassenhaus(g, K)`. I saw modular factorization (377), Hensel lifting (387) and, in the degree-200 and degree-288 cases, recombination of lifted factors (394–428). For example, the degree-288 polynomial had 48 modular factors at prime 5.

I isolated the cost by capturing each displayed polynomial just before factorization. Calling `factor_list()` over QQ on each alone exceeded 4 s. For comparison, I independently computed the polynomial of each partial sum and verified by exact division that it divides the captured polynomial. Factoring each smaller polynomial over QQ took under 0.01 s and returned a single irreducible factor.

For that degree check I used `z = exp(I*pi/n)` for n = 66, 70 or 84. I expressed twice each cosine as `z**k + z**(-k)` and each sine by its complementary cosine. For √7 and √11 I used the sum of `z**(j*j*(2*n//p) - n//2)` for j from 0 to p−1, reduced exponents modulo 2n, checked its square modulo Φ₂ₙ and checked the numerical embedding. For the first row I used the remaining term with its sign reversed, using the zero identity verified in triage. For a representative P(z) the square-free part of `resultant(Φ₂ₙ(z), x - P(z), z)` counts the distinct images under the field embeddings.

Two controls distinguish this cost from the value of the result. The level-14 zero sum only reached degree 9 and returned `x` in 0.067 s. The sign flip leaves `8*sin(16*pi/35)`, whose reduced form gave the degree-24 answer in 0.044 s without the expensive additions.

## compose=False — unrecognized expressions in bottom_up_scan

The five `sum … compose=False` checks and `short sum level 14 compose=False` fail in `_minpoly_groebner` in `sympy/polys/numberfields/minpoly.py`. The order at 888–891 matters.

```python
if res is None:
    bus = bottom_up_scan(ex)
    F = [x - bus] + list(mapping.values())
    G = groebner(F, list(symbols.values()) + [x], order='lex')
```

The local scanner handles rationals, I, sums, products, rational powers and conjugates (794–836). It ends with this branch and fallback (837–843).

```python
elif ex.is_AlgebraicNumber:
    if ex not in mapping:
        return update_mapping(ex, ex.minpoly_of_element())
    else:
        return symbols[ex]

raise NotAlgebraic("%s does not seem to be an algebraic number" % ex)
```

`is_AlgebraicNumber` tests for an explicit `AlgebraicNumber` object. An unevaluated trig function has no matching branch here, even when its value is algebraic. The trig dispatch at 623–634 belongs to `_minpoly_compose`, which this method bypasses.

I counted calls to the module's `groebner` and recorded the exception frames. All six traces ended at line 843 with **zero** basis calls. In table order for the first five rows, the rejected expressions were `cos(23*pi/66)`, `sin(pi/33)`, `sin(10*pi/33)`, `sin(8*pi/35)` and `sin(5*pi/28)`. The short sum failed on `sin(3*pi/14)`. The reciprocal in row one led through line 809, `minpoly_base = _minpoly_groebner(ex.base, x, cls)`. The others descended through addition and multiplication.

The same exception occurs for `sin(pi/7)` alone. With `1 + AlgebraicNumber(sin(pi/7))` the scanner reached one basis computation and returned the shifted sextic. In the level-12 control, ordinary `cos(pi/12)` evaluates to radicals and the sum returned `x` with one basis call. Changing just that cosine to `cos(pi/12, evaluate=False)` reproduced the line-843 exception with zero calls.

## Related issues

I searched SymPy issue titles, bodies and comments for minimal-polynomial names, `NotAlgebraic`, `compose=False`, the scanner and composition function names, and slow or stalled computations. I found shared causes for parts of other issues, but no duplicate covering both failures.

### Same excessive factorization in _minpoly_op_algebraic_element

I used the same degree and timing wrappers on these examples. In each case related operands produce a polynomial containing extraneous factors or multiplicities, and the time is spent in the call at line 289.

- **#8349, comment 60989070.** I ran the four-term `minpoly` example involving `sin(17*pi/45)` and `cos(19*pi/90)`. After a costly product, addition of the third term produced degree 24 × 24 = 576 at 21.4 s. Factoring it was still in progress at 60 s. All operands lie in the real subfield of the 180th cyclotomic field, of degree 24. The original assumptions question is separate.
- **#19195.** I ran `minimal_polynomial('sqrt(1 + 2**(1/5)) + 2**(1/5)*sqrt(1 + 2**(1/10))', x)`. Both terms involve the same tenth root. Factoring the degree-200 sum took 2.29 of 2.75 s, producing degrees 40 and 160. The answer had degree 40.
- **#21430, comment 832258663.** With `a = 13*pi/45`, `minimal_polynomial(sin(a)/cos(a), x)` reached the same factorization via the multiplication branch, degree 12 × 24 = 288. It was still factoring at 9 s. Direct `tan(a)` returned degree 24 in 0.056 s. The original exception for tangent was in the default method's dispatch and is already resolved.
- **#21528, comment 849535813.** The original equation simplified quickly here. I ran the isolated `minpoly` input `-sqrt(11) + sqrt(10) + 2*sqrt(7) - sqrt(2)*(4+I) + I`. The final term `-sqrt(2)*I` reuses two generators already present. The degree-32 prefix and degree-2 term yielded degree 64. At 8 s Zassenhaus was still testing subsets of 32 modular factors.
- **#22400.** For `root(2,3) + root(3,3) + (-1+I*sqrt(3))*root(5,3)/2`, expansion split the last term into two sharing the same cube root. The final 27 × 6 factorization exceeded the 10 s run. Writing the multiplier as `exp(2*pi*I/3)` kept that term together. The final composition then had degree 27 and the call finished in 0.072 s.
- **#31287, H6.** I ran `ratint` on `1/(x**3-x**2-1)` and `(3*x**3-3*x-2)/(4*x**2*(-2*x**3+2*x**2+2))`. Both traces went through `log_to_atan`, sign queries and `minimal_polynomial` on dependent radicals. In each, an 18 × 6 sum split into degrees 18, 18, 36 and 36, then another 18 × 6 factorization was still running at 7 s. The overlap is this cost inside the integration calls.

### Same missing representation in the Gröbner scan

- **#5888.** Its original traceback for `minpoly(exp(I*pi/8))` shows the same final raise in `bottom_up_scan`. I reproduced it at line 843 with `compose=False` and zero basis calls. Today's default returned `x**8 + 1`. The exponential, like the trig functions here, has a composition handler but no scanner case.
- **#23677, the comment about raw RootOf inputs.** I took roots 0 and 1 of the issue's `4000000*x**3 - 239960000*x**2 + 4782399900*x - 31663998001` as `CRootOf` objects. With `compose=False`, each alone and their sum reached line 843 with zero basis calls. Summing the two explicit `AlgebraicNumber` objects gave a cubic with one basis call. The original report of ambiguous factor selection is separate.

### Candidates excluded

- **#14494** concerns selection over an algebraic ground field. These checks use QQ throughout. **#23018** discusses the general cost of calling `minpoly` from assumptions without identifying a specific failing composition.
- **#5994** describes an expensive seven-variable Gröbner system. The six exceptions here precede basis construction. **#5934** and **#5986** reached polynomial conversion inside `groebner`. **#19760** and **#22559** concern the scanner's handling of powers, which already have a branch.
- **#6868** added a rational constant. I measured 1 × 16 → 16 with a single factor. **#7113** produced a product of powers and returned a degree-109 polynomial without a composed sum. **#8354** expanded to zero before any expensive composition in my run.
- **#5461** reports an `evalf` error. Its later quartic residual `(x**4-3*x+4).subs(x, solve(x**4-3*x+4, x)[0])` did produce redundant factors, but `minpoly` returned `x` in 1.95 s with substantial time in numerical factor selection. I could not attribute the reported numerical error to factorization.
- **#8352** rejected `exp_polar(0)` in the default dispatch in my run. **#8353** failed in `_separate_sq`. **#21761** concerns extension factorization and its `tan(pi/7)` example now succeeded. **#22605** reported a wrong cosine polynomial. My run returned `8*x**3 - 6*x - 1`.
- **#7574** concerns a wrong polynomial for a sum of powers of −1. **#14831** and **#19732** reached `_choose_factor` with unsuitable or ambiguous candidates. The slow steps here were still factoring before selection.
- **#23007** and **#23163** describe solver stalls and use successful `minpoly` calculations in discussion. I found no trace tying their stalls to these operations. Of the integration reports mentioned in H6, **#13460** reports a wrong definite value, **#23605** shows real-root counting, and **#12131** concerns the form of a `RootSum` answer.

## Limits

I did not wait for the six full default calculations to finish, establish their final answers experimentally or reproduce the reporter's hardware timings. I did not test FLINT, other ground domains or arbitrary denominators. The linkage search covered the local SymPy issue copy, including comments, without an exhaustive search of discussions, mpmath or unrelated downstream callers. I used the indicated subexpressions for partial matches and did not replay all historical releases or every example in the excluded reports.
