import json
V = [
 {"record": 8, "verdict": "agree", "close": [29315, 30849], "keep_open": [], "keep": 17594,
  "note": "On master all three return a tuple whose second coordinate is Complexes: {(log(3 - 2**y)/log(2), Complexes)}, {(4 - y, Complexes)}, {(log(2**(2*n))/log(2), Complexes)}. The admitted points y=-1, (2,2) and (0,0) give 13/2 instead of 5, a sum of 8 instead of 10, and a residual of 3, all checked by hand. With 17594/fixes/preserve-conditions.diff applied, all three (and the real-symbol variants) return the whole system as an unsolved ConditionSet: no wrong answer, but no explicit solution either, so 17594 must stay open for the actual solving. Before closing, note the open PRs #29979 ('Fixes #29315') and #30856 ('Fixes #30849'), which the record does not mention: they should be relinked to the keeper or reviewed together.",
  "already_known": False},
 {"record": 9, "verdict": "agree", "close": [28617], "keep_open": [], "keep": 26288,
  "note": "On master diff(X, Y) for independent n x 1 MatrixSymbols, (a.T*a).diff(X) and sqrt(a.T*a).diff(X) all stay as Derivative, while diff(X+Y, Y) gives I. A.diff(X) and Identity(3).diff(X) also stay formal. With 26288/fixes/derivatives.diff all of these evaluate to zero (ZeroArray for the 4-index cases), and diff(X+Y, Y) is still I. The coefficient questions in #26288 were already answered in its thread (coeff and linear_eq_to_matrix both work). #28617's only PR (#28631) was closed as AI-generated; its reviewer's remark that even A.diff(X) stays unevaluated is exactly #26288. Carry over the sqrt(a.T*a) case as a test.",
  "already_known": False},
 {"record": 10, "verdict": "agree", "close": [26950], "keep_open": [], "keep": 28799,
  "note": "On master f(x).diff(x), f(x).diff() (x = MatrixSymbol('x', n, 1)) and L(X).diff(X) (X 3x3) all raise the same NotImplementedError ('derivative of a function of a non-scalar argument is not supported', arrayexpr_derivatives.py:80). That guard was added on purpose in bd761f4f58, so #26950's silent zero is gone, and what remains is its request for a formal gradient, which is #28799's output 5. With 28799/fixes/matrix-gradient.diff all three return Derivative(f(x), x) / Derivative(L(X), X). #28799 is the better keeper: the maintainer opened it for himself, and it also covers the uncalled L.diff(X), which still returns PermuteDims(...). The links in #26950 to #26585/#26561 are about different bugs, so nothing is lost there.",
  "already_known": False},
 {"record": 11, "verdict": "agree", "close": [15743], "keep_open": [], "keep": 28486,
  "note": "Bounded runs on master: the 15-term zero sum from #15743 did not finish in 40 s, (a-b).evalf() from the 2021 comment took 8.1 s, and CRootOf(x**12-..., 11).evalf(100) from #28486 did not finish in 60 s. With 15743/fixes/isolate-edge.diff alone, they took 3.3 s, 0.7 s and 2.7 s, so the same complex-root refinement is the bottleneck. Both threads end in the same maintainer conclusion: refinement should use interval Newton. Closing loses the 2021 add_terms/significance-arithmetic analysis of exact-zero sums, which is a separate evalf design point. #15743 is also cited by #22736 and #31017 as the reference for slow zero-sum evalf, so move the sum and a pointer to that discussion into #28486.",
  "already_known": False},
 {"record": 12, "verdict": "agree", "close": [26477, 31365], "keep_open": [], "keep": 29751,
  "note": "On master, both #29751 integrals give the negatives of B(4/3,3/2) and B(1/4,1/2). In #26477, z**(x-1/2)*sqrt(1-z) with symbolic positive x gives -sqrt(pi)*gamma(x+1/2)/(2*gamma(x+2)), while its main (1-z)**(y-1) examples are now correct. All six #31365 variants (real, positive and plain x) give -5pi/128, -7pi/256, -7pi/256 and -7pi/1024. With 31365/fixes/shifted-powers.diff every one of these has the right sign, and the general cases are unchanged. #26477 (older, with a commenter's diagnosis of the shifted primitive) would be an equally good keeper. #31365 has an open PR #31380 that needs relinking, and the catalogue lists the open #29792 as another duplicate, which the record leaves out.",
  "already_known": False},
 {"record": 13, "verdict": "agree-in-part", "close": [30231],
  "keep_open": [
    {"issue": 23566, "why": "Better keeper than #30236: oldest (2022), opened by a member, and comment 1145517472 already points at the cause (the powdenest step turning sqrt(x**2) into x). #30236 also contains a second, different bug (the reciprocal root) that belongs with #18060/#30319 item 5."},
    {"issue": 30234, "why": "A different kind of integrand (1/(1+sqrt(1-x**2)), meijerg=True). The catalogue fix for the proposed keeper (30236 binomial-root.diff) leaves its -2+0.1i residual unchanged. It still fails at 2+0.1i (0.029+0.866i) even under the record's own probe, and it has its own open PR #30259 that edits that powdenest line. Cross-link it to #23566 rather than close it."}],
  "keep": 23566,
  "note": "Master residuals f-F' agree with the record: 1.155 at -2 (23566, meijerg), 1.701 at -4 (30231), 0.0765-1.149i at -2+0.1i (30234), -1.789i at x=-3, a=2 (30236 first example). Replacing powdenest(..., polar=True) at meijerint.py:1740 with unpolarify clears all four at those points. That is only a probe, not a fix. 30236/fixes/binomial-root.diff fixes 23566, 30231 and both #30236 examples but not 30234. #30231's thread already says 'See also #23566', so closing it against #23566 is the natural step. Open PRs #30259 (Fixes #30234) and #30528 (Fixes #30236) target these issues.",
  "already_known": False},
 {"record": 14, "verdict": "disagree", "close": [],
  "keep_open": [{"issue": 18060, "why": "It is the same bug as #30319 item 5 (first example), but #18060 is the older (2019), dedicated, 'Wrong Result' issue with the proposed correct Piecewise. Closing it in favour of one item of a six-item umbrella report points the wrong way: keep #18060 and point #30319 item 5 (and #30236's reciprocal-root example) to it."}],
  "keep": 18060,
  "note": "On master integrate(1/x/sqrt(x*x-1), (x, -oo, -2)) is still pi/6 instead of -pi/6, and the primitive's residual is -0.577 at -2. #30319 5a (a = sqrt(2)) fails the same way (-0.0768 at -333/64). The finite integral on [-3,-2] is now correct. 30236/fixes/binomial-root.diff fixes the 18060 improper integral, its primitive and #30319 5a/5b, but not 5c (x**2*cos(acsc(x))), and the line-1740 probe fixes none of them. #30319 5b (sqrt(x**2-1)/x) is the same integrand family as #30231 in record 13, so the two records split one family of negative-axis radical antiderivatives into two groups, using a probe that does not match any real fix.",
  "already_known": False},
]
with open('verdicts.jsonl', 'w') as fh:
    for v in V:
        fh.write(json.dumps(v) + '\n')
print(len(V))
