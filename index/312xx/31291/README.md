# 31291: sympy/assumptions and sympy/logic: code review and bug hunt, 62 verified defects (ask answers contradicted by witnesses, refine, boolalg, satisfiable)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31291](https://github.com/sympy/sympy/issues/31291) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-12-06 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of the new assumptions system (`sympy/assumptions`) and of `sympy/logic`, listing **62 verified defects**: `ask` answers (True/False) contradicted by a concrete value, wrong `refine` results, crashes in the satask/lra machinery, Boolean simplifications that change the truth value, wrong `satisfiable` models, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283), `sympy/solvers` (#31286), `sympy/integrals` (#31287), `sympy/sets` + `sympy/concrete` (#31288) and `sympy/polys` (#31289) and leaves out what is already listed there and in #31275 (which has about 33 wrong `test_query.py` expectations). It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20).

### Method

- The code was split into five parts (number predicates, set and matrix predicates, the ask/satask/refine machinery, boolalg, the SAT and LRA solvers) and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Every True/False answer from `ask` was checked against concrete witnesses that satisfy the assumptions (numbers including 0, oo, -oo, zoo, I, algebraic and transcendental values, and explicit numeric matrices for matrix predicates); every `refine` result numerically; every Boolean transformation by exhaustive truth tables (and dense sampling of real values for formulas with relationals); `satisfiable` against brute-force enumeration and, with `use_lra_theory=True`, against an independent linear-programming check.
- Fuzzing covered about 3600 random compound-assumption queries, 9000 CNF conversions, 1200 random Boolean formulas, 1800 relational Boolean formulas and random CNF instances against brute force. About 75 hypotheses were checked and refuted; they are not listed.
- Each item was searched for in the existing issues and PRs. Two are already reported: H10 = #30618 / #30610 (open PRs #30631, #30612, #30660) and A9 = #29603 (closed as not planned, but still reproduces; open PR #29407). Open PRs #30339 and #30731 change the code of H8 and N5. Another 28 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| order, ntheory, common and calculus predicates | 13 (N1-N13, N14 merged into H6) | `ask(Q.nonzero(I*y))` is False (y = I gives -1); `ask(Q.prime(I*atanh(3)))` is True; `ask(Q.even(x**2), Q.irrational(x))` is False (sqrt(2)**2 = 2); `ask(Q.finite(1/x), Q.infinite(x))` is False; `ask(Q.positive(acos(2)))` crashes |
| sets and matrices predicates | 18 (H1-H18) | `ask(Q.symmetric(X + X.T))` is False; `ask(Q.hermitian(X*Y), Q.hermitian(X) & Q.hermitian(Y))` is True; `ask(Q.real(2**x), Q.imaginary(x))` is False; `ask(Q.complex(log(x)), Q.zero(x))` is True; matrix slices and powers inherit the wrong answer (two tests assert it) |
| ask, satask, sathandlers, cnf, refine, relations | 11 (A1-A11) | `ask(x > y, Q.positive(x) & Q.negative(y))` raises "inconsistent assumptions"; `ask(Q.zero(1/x), Q.infinite(x))` is False; `refine((-1)**(2*n + 1/2), Q.integer(n))` crashes; the Mul "imaginary" fact is exponential in the number of factors |
| logic/boolalg.py | 12 (B1-B12) | `Equivalent(Eq(x, y), Eq(y, x), a)` gives `a`; `ITE(Eq(a, b), b, c)` gives `c`; `Xor(a, b, c).subs(Xor(a, b), c)` gives `c`; `bool_map` returns mappings that do not make the expressions equivalent |
| logic: inference, dpll2, lra_theory, dimacs | 8 (L1-L8) | `satisfiable(..., use_lra_theory=True)` returns models that violate the constraints (`Eq(x, 0)` False with `x >= 0` and `x <= 0`; `x**2 < 0` satisfiable); the DIMACS loader reads `1 0 -1 0` as satisfiable; `minimal=True` is ignored |

Several items name the root cause of a wrong test expectation already filed in #31275 or extend an item of #30900; they are linked in the item.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and a witness, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31291#issuecomment-7114093863): N1-A11 (assumptions: order, ntheory, common and calculus predicates; assumptions: sets and matrices predicates; assumptions: ask, satask, sathandlers, cnf, refine, relations)
- [Comment 2](https://github.com/sympy/sympy/issues/31291#issuecomment-7114095655): B1-L8 (logic/boolalg.py; logic: inference, dpll, dpll2, lra_theory, dimacs)

