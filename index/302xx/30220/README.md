# 30220: manualintegrate: clustering the Rubi rule set into a few algorithmic meta-rules (analysis, implemented rules, roadmap)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30220](https://github.com/sympy/sympy/issues/30220) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-06 |
| **Updated** | 2026-08-07 |

## Body

## Goal and methodology

This is **not** a proposal to port Rubi into SymPy rule-by-rule. The goal is the opposite: to use the [Rubi rule set](https://github.com/Upabjojr/rubi-integrate) (7,707 pattern-matching rules) as a *mining ground*, looking for **non-standard, sometimes unusual integration rules that do not appear in textbooks as such, but which each cluster tens to hundreds of Rubi's patterns into a single algorithmic rule** for `manualintegrate`. Rubi enumerates instances; we look for the generating principles behind whole blocks of instances, implement each principle once, and let SymPy's existing machinery (`ratint`, radical/Euler substitutions, partial fractions, integration by parts) finish the job. Rubi's massive test suite of integrals, and its constraint annotations (which are effectively precomputed solvability conditions), then serve as a ready-made benchmark and oracle for validating each meta-rule.

This issue summarizes the analysis, the first three meta-rules already implemented (PR to follow shortly), and a roadmap of proposed follow-ups, so the design can be discussed in the open.

## What the Rubi corpus actually is

Classifying every rule by its right-hand side:

| RHS type | Count | Share |
|---|---:|---:|
| Recurrence (RHS contains another `Int`) | 5,496 | 71% |
| Substitution (`Subst(...)`) | 1,270 | 16% |
| Closed form | 941 | 12% |

So Rubi is mostly *recurrences and substitutions*, not a table of integrals. The substitution rules cluster sharply by target: $u$ = rational/Möbius function (222), $u=\sqrt{\cdots}$ (134), $u=\tan$ (104), $u=\sin$ (104), $u=1/x$ (97), $u=x^n$ (90), $u=\cos$ (46), $u=\cot$ (46), $u=\csc$ (20), hyperbolic analogues (~70), inverse functions and logs (~40).

Abstracting each pattern by treating $x^n$, $a+bx$, $\sin(e+fx)$, $\exp$, $\log$, $\arcsin(cx)$, … as an opaque kernel $K$ shows the dominant integrand shape in every chapter (except special functions) is a **product of powers of polynomials in one kernel**, e.g. $(a+bK)^m(c+dK)^n K^p$ — 86% of the trig chapter, 88% of exponentials, roughly 2/3 to 3/4 of the inverse-function chapters.

Two structural facts follow from reading the rules themselves:

1. **Chapters 5/7 (inverse trig/hyperbolic, 1,379 rules) are chapters 4/6 conjugated by one substitution**: Rubi literally rewrites `Int[(a+b*ArcSec[c x])^n]` as `Subst[Int[(a+b x)^n Tan[x] Sec[x]], x, ArcSec[c x]]`.
2. **Chapter 4's algebra is chapter 1's**: under $u=\sin t$, $\tan t$ or $\sec t$ the dominant trig skeletons become products of binomials in $u$.

So Rubi ≈ one algebraic core, conjugated by a handful of substitutions, plus recurrences that could in principle be *derived at runtime* rather than tabulated.

## The meta-rules

Each rule below has a name for discussion purposes, the implementing function name where applicable, and the Rubi block it clusters.

### Implemented (branch `manualintegrate-bioche`, PR to follow)

All three sit at the end of the `integral_steps` heuristic chain, so they fire only on integrands that previously returned `DontKnowRule` — no existing results change.

**1. The Bioche selector** (`bioche_rule`) — rational functions $R(\sin t, \cos t)$ (or of $\sinh,\cosh$) with $t = a+bx$, via the classical [Bioche rules](https://en.wikipedia.org/wiki/Bioche%27s_rules): test the three symmetries of the differential form $R\,dx$ and substitute accordingly,

| invariance of $R\,dx$ | substitution | identity used |
|---|---|---|
| $t \to -t$ ($R$ odd in $\sin$) | $u=\cos t$ | $\sin^2 t = 1-u^2$ |
| $t \to \pi - t$ ($R$ odd in $\cos$) | $u=\sin t$ | $\cos^2 t = 1-u^2$ |
| $t \to \pi + t$ | $u=\tan t$ | $\cos^2 t = 1/(1+u^2)$ |

with hyperbolic analogues $u=\cosh t,\ \sinh t,\ \tanh t$. The chosen substitution is *guaranteed* to produce a rational integrand; the rewriting is exact polynomial arithmetic (even/odd-part extraction on numerator and denominator), not `simplify`. Examples now solved:

$$\int\frac{\sin^3 x}{2+\cos x}\,dx,\qquad \int\frac{\cos^3 x}{1+\sin^2 x}\,dx,\qquad \int\frac{dx}{\sin^2 x+4\cos^2 x},\qquad \int\frac{dx}{\sinh^2 x+4\cosh^2 x},$$

including symbolic-parameter variants like $\int \sin^3 x/(a+\cos x)\,dx$. It composes with `trig_expand_rule` to cover mixed frequencies ($\int \sin 2x/(2+\cos 3x)\,dx$) at zero extra cost. The no-symmetry fallback $u=\tan(t/2)$ (Weierstrass) is deliberately left to the separate half-angle work; Bioche then acts as the selector that reserves the half-angle substitution (with its messier antiderivatives and discontinuity issues) for cases that genuinely need it. Clusters the $u=\sin/\cos/\tan/\cot/\csc/\sec$ substitution blocks (~330 rules) plus hyperbolic analogues (~70) plus the 22-rule mixed-frequency file, and terminates the integer-exponent slices of the 1,522 trig recurrences. Properly resolves #18527.

**2. Inverse-kernel conjugation** (`inverse_kernel_rule`) — powers of inverse trig/hyperbolic functions of linear arguments, via $u = F(a+bx)$, i.e. $x = (F^{-1}(u)-a)/b$:

$$\int \arcsin^3 x\,dx,\qquad \int x\arctan^2 x\,dx,\qquad \int \arcsin^2(2x+1)\,dx,\qquad \int \mathrm{arcsinh}^2 x\,dx,\ \ldots$$

This is the single move that generates Rubi's chapters 5 and 7 (1,379 rules): the inverse-function chapters are the trig chapters *conjugated* by this substitution. A small `URule` subclass trig-expands before back-substituting, so $\sin 2u$ evaluates on $u=\arcsin x$ to $2x\sqrt{1-x^2}$. Non-elementary cases ($\int\arctan^2 x\,dx$, which needs polylogarithms) correctly stay unevaluated.

**3. The Möbius flip** (`reciprocal_rule`) — improper binomial powers $\bigl(a + b/(e+fx)^n\bigr)^p$ with fractional $p$, via the Möbius substitution $u = 1/(e+fx)$:

$$\int\frac{dx}{x^2\sqrt{1+x^{-2}}} = -\mathrm{arcsinh}\frac1x,\qquad \int\sqrt{1+(x+1)^{-2}}\,dx,$$

and it unlocks $\int x\,\mathrm{arcsec}\,x\,dx$ and $\int x\,\mathrm{arccsc}\,x\,dx$, whose by-parts remainder $1/\sqrt{1-x^{-2}}$ is exactly such a binomial. Fires only when the flip removes the improper power (which also prevents endless Möbius chains). Clusters the $u=1/x$ block (97 rules incl. section 1.1.4) and the $\mathrm{arcsec}/\mathrm{arccsc}\to\arccos/\arcsin$ glue; together with the existing `sqrt_fractional_linear_rule` it completes the practical core of Möbius normalization.

**Empirical measurement** (same 48-integral battery on master vs branch): solved integrals go from **12 → 41**, with zero regressions in the 10-integral control group. Full `test_manual.py`, doctests and `test_integrals.py` pass; two tests that *documented* limitations (`test_issue_18527`, and the $x\,\mathrm{arccsc}(ax)$ / $x\,\mathrm{arcsec}(ax)$ asserts in `test_manualintegrate_inversetrig` that expected an unevaluated remainder `Integral`) were updated to assert the now-evaluated, derivative-verified results.

### Proposed follow-ups (each a verified coverage gap today)

**4. Algebraic unmasking** — *the exponential of an inverse hyperbolic function is an algebraic function in disguise.* Rubi 7.3.6 (82 rules) opens with

$$e^{n\mathrm{arctanh}(ax)} = \left(\frac{1+ax}{1-ax}\right)^{n/2},\qquad e^{n\mathrm{arcsinh} x} = \left(x+\sqrt{x^2+1}\right)^{n},$$

with $\mathrm{arccosh}/\mathrm{arccoth}/\mathrm{arcsech}/\mathrm{arccsch}$ analogues. Verified: $\int e^{3\mathrm{arctanh} x}dx$ and $\int x\,e^{\mathrm{arctanh} x}dx$ currently fail, while their unmasked forms already integrate via `sqrt_fractional_linear_rule` — so the rule costs a few lines and inherits all the Möbius machinery. (Complex sibling: 5.3.6, 76 rules, $e^{n\arctan(ax)} = (1-iax)^{in/2}(1+iax)^{-in/2}$, for a later real-form treatment.)

**5. Radical conjugation** (Rubi 9.3) — rationalize by the conjugate:

$$\frac{1}{e\sqrt{a+bx^n}+f\sqrt{c+dx^n}} = \frac{e\sqrt{a+bx^n}-f\sqrt{c+dx^n}}{e^2(a+bx^n)-f^2(c+dx^n)},$$

where the denominator on the right is polynomial. Verified failing: $\int dx/(\sqrt{x+1}+\sqrt{x-1})$, $\int dx/(2\sqrt{x+2}+3\sqrt{x-1})$. The most classical rationalization trick in teaching, currently absent from `manualintegrate`.

**6. The exponent-ladder collapse** (Rubi 1.1.4 + 1.2.4, ~109 rules) —

$$\left(a x^{j}+b x^{n}\right)^{p} \longrightarrow x^{jp}\left(a+b x^{n-j}\right)^{p}:$$

factor out the lowest power so the exponents form a proper ladder. Branch subtlety worth copying from Rubi: for fractional $p$ it multiplies by the *piecewise-constant* ratio of the two forms instead of asserting $(AB)^p = A^pB^p$. Verified failing: $\int dx/\sqrt{x+x^3}$, $\int\sqrt{x^2+x^6}\,dx$.

**7. The perfect-derivative detector** (Rubi 9.1, 21 rules) — recognize $u\,(fg'+f'g)$ and quotient-rule shapes before `AddRule` destroys them. Structural failure it fixes: `manualintegrate` splits

$$\int\frac{x\cos x-\sin x}{x^{2}}\,dx = \frac{d}{dx}\!\left(\frac{\sin x}{x}\right)\text{-integrand}$$

into two special-function pieces and never notices the sum is a perfect derivative (verified failing today). Proposed micro-ansatz: for $N/D^2$-shaped integrands try $\int = f/D$ with $f$ from a small basis of the present transcendental kernels, differentiate, solve the linear system. This is the smallest deployable slice (~50 lines) of rule 8.

**8. The shift-ansatz engine** (long-term centerpiece) — 71% of Rubi, its ~5,500 recurrences, need not be stored; they can be *derived at runtime*. For $F=\prod_i P_i(u)^{p_i}$ with kernel $u$ of known derivative and low-degree polynomials $P_i$, make the ansatz

$$\int F\,dx = \sum_j c_j M_j + d\int G\,dx,$$

where the $M_j$ are the finitely many exponent-shifted monomials of $F$ and $G$ is its exponent-reduced sibling; differentiate and solve the small linear system for $c_j, d$. Every solved instance *is* a human-readable reduction formula, so the pedagogical character of `manualintegrate` is preserved by construction ("apply the reduction formula $\int\sec^n = \frac{\sec^{n-2}\tan}{n-1}+\frac{n-2}{n-1}\int\sec^{n-2}$"). Termination is governed by Chebyshev-type integrality conditions on the exponents; Rubi's constraints and test suite form the validation oracle. Suggested first milestone: the binomial family $\int x^m(a+bx^n)^p\,dx$ with its four shift directions (covers most of chapter 1.1's 1,382 rules).

## Coverage estimate

On a family basis, the three implemented meta-rules make the integrand families of roughly **950–1,000 of Rubi's 7,707 rules (~12–13%)** newly solvable by `manualintegrate`; the cheap proposed rules 4–7 add ~230 more; the shift-ansatz engine is the path to the recurrence majority.

## Curiosities found while mining (future threads)

* Rubi 1.2.4 contains the substitution
  $$u = \frac{x\,(2a+bx^{\,n-2})}{\sqrt{a x^{2}+b x^{n}+c x^{2n-2}}},$$
  whose derivative is *rational* — a strange and powerful trick that deserves independent study.
* A pre-existing cosmetic issue surfaced: `euler_substitution_rule` (running before `trig_substitution_rule`) picks $\sqrt{c}=i$ on negative leading coefficients, producing correct-but-complex antiderivatives for real integrands such as $\int x\,\mathrm{arcsec}\,x\,dx$ (the expression is real on the domain since $\lvert\sqrt{1-1/x^2}+i/x\rvert=1$). Reordering those rules changes many existing outputs and deserves its own discussion.
* Compositionality is doing real work: several Rubi blocks (the mixed-frequency trig file $(a\sin mx+b\cos nx)^p$, the $F\bigl(\sqrt{(d+ex)/(f+gx)}\bigr)/\text{quadratic}$ rules in 9.3) turned out to be covered *for free* by composing new meta-rules with existing ones (`trig_expand_rule`, `find_substitutions`).

Comments and criticism welcome — in particular on the shift-ansatz engine design and on which of rules 4–7 to prioritize.

