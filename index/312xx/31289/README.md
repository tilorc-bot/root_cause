# 31289: sympy/polys: code review and bug hunt, 129 verified defects (roots, factorisation, gcd/sqf, domains, DomainMatrix, ring series, flint backend)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31289](https://github.com/sympy/sympy/issues/31289) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-12-11 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/polys`, listing **129 verified defects**: wrong roots, wrong factorisations and square-free decompositions, wrong gcds, resultants and discriminants, wrong polynomial operations through the public `Poly` API, wrong conversions and unifications between domains, wrong `DomainMatrix` results, wrong ring series, disagreements between the python and python-flint backends, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283), `sympy/solvers` (#31286), `sympy/integrals` (#31287) and `sympy/sets` + `sympy/concrete` (#31288) and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20). Unless an item says otherwise, the results are with the default python ground types; items that need gmpy2 or python-flint say so.

### Method

- The package was split into ten parts (polytools, representations, dense arithmetic, gcd/resultants/square-free, factorisation, roots and number fields, matrices, domains, series, Groebner/agca/special polynomials) and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Every result was compared with an independent computation: expression-level arithmetic, brute force over small cases, the Sylvester determinant for resultants, mpmath (`polyroots`, Taylor coefficients) for roots and series, `Matrix` and exact `Fraction` arithmetic for `DomainMatrix`, a second algorithm (Buchberger vs f5b, Zassenhaus vs Berlekamp, python vs flint backend) where SymPy has two.
- Fuzzing covered several thousand random cases per area (for example 1440 Groebner systems, about 2500 dense-arithmetic cases, 800 backend comparisons, 600 `roots()` cases, 400 series identities). About 160 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Six are already reported, at least in part, and are marked in the item: T1 = #20484, E8 = #23479, F2 = #18749 (root cause added), R9 = #30837 (open PR #31217), M1 = #23775 (closed, but still reproduces), O8 = #21428 (partly). Another 35 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| polytools.py, polyfuncs.py, partfrac.py | 20 (T1-T22, without T6, T21) | `Poly.subs` turns an expression into a generator; three Polys mod 2 give a Groebner basis over ZZ; `homogenize(x)` overwrites terms; `symmetrize(s1**2 + s2**2)` is wrong; `apart(full=True)` undoes itself |
| polyclasses.py, rings.py, fields.py, polyutils.py, polymatrix.py | 20 (C1-C20) | zero coefficients stored over GF(p) by `from_dict` (a 2025 regression); `PolyMatrix` swaps variables; `DMP / ground` multiplies; flint backend `prem` and `slice` wrong; `x // a` raises where `divmod` works |
| densebasic.py, densearith.py, densetools.py, compatibility.py | 11 (D1-D11) | multivariate `Poly.slice` is wrong; `quo_ground` leaves leading zeros (a zero Poly of degree 1); float division raises `PolynomialDivisionFailed`; five compatibility wrappers always crash |
| euclidtools.py, sqfreetools.py, subresultants, resultants | 11 (E1-E11) | `is_sqf` True for `(x + 1)**3` mod 3; discriminants over GF(p) lose a factor; 4-variable Macaulay resultant has an extraneous factor; `gcdex(x, 0)` crashes |
| factortools.py, galoistools.py | 3 (F1-F3) | multivariate factorisation over an algebraic field hangs for factors like `x - y`; Berlekamp declares reducible polynomials irreducible |
| polyroots.py, rootisolation.py, rootoftools.py, numberfields | 10 (R1-R10) | all five roots wrong for `x**5 + 5*x**3 + 5*x + 1` (and `solveset` over the reals gives `EmptySet`); `filter='R'` drops real roots; `primes_above` hangs; `count_roots` miscounts boundary multiplicities |
| polys/matrices, polys/solvers.py | 10 (M1-M10) | `linsolve` returns `nan`; `fflu` gives a wrong factorisation with off-diagonal pivots; explicit zeros in sparse matrices break `rank` |
| polys/domains | 18 (O1-O18) | `QQ.cyclotomic_field(n)` elements cannot be converted; `QQ<I>.unify(RR)` gives `RR`; equal domains hash differently; `GF(5)(1) + GF(3)(2)` is accepted; `GF(9).is_unit(3)` is True |
| ring_series.py, polys/series, puiseux.py | 19 (S1-S19) | `rs_series(sin(1/(1 - a)), a, 3)` is not a series; `rs_series` hangs on an identically zero factor; flint backend overstates precision in division; many crashes at small precision |
| groebnertools.py, distributedmodules.py, agca, specialpolys.py | 7 (G1-G7) | local-order module computations hang; `GroebnerBasis.contains((x**2 - 1)/2)` crashes; `interpolating_poly(2, x0)` gives `nan` |

T6 (count_roots) was merged into R5 and T21 (deprecation warning when sorting modular factors) into F3.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31289#issuecomment-7113038491): T1-D11 (polytools.py, polyfuncs.py, partfrac.py, constructor.py; polyclasses.py, rings.py, fields.py, polyutils.py, polyoptions.py, monomials.py, polymatrix.py; densebasic.py, densearith.py, densetools.py, compatibility.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31289#issuecomment-7113040308): E1-M10 (euclidtools.py, sqfreetools.py, subresultants_qq_zz.py, multivariate_resultants.py; factortools.py, galoistools.py; polyroots.py, rootisolation.py, rootoftools.py, numberfields; polys/matrices, polys/solvers.py)
- [Comment 3](https://github.com/sympy/sympy/issues/31289#issuecomment-7113042027): O1-S19 (polys/domains; ring_series.py, polys/series, puiseux.py)
- [Comment 4](https://github.com/sympy/sympy/issues/31289#issuecomment-7113043840): G1-G7 (groebnertools.py, distributedmodules.py, agca, specialpolys.py)

