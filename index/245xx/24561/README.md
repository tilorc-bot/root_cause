# 24561: Laplace and Inverse Laplace: Work plan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24561](https://github.com/sympy/sympy/issues/24561) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2023-01-21 |
| **Updated** | 2026-01-10 |

## Body

The complete re-write for the Laplace (LT) and inverse Laplace (ILT) transform will take considerable time and many steps/PRs. This first entry of this issue shows my plan present work plan, which I will keep on editing. Please comment if you have questions / suggestions, and check back. This list will change often ;)

To Do:
- [x] Move LT/ILT to a separate file. (#24563)
- [x] ILT: Re-write ILT to give it the same structure as LT, and implement the rules necessary for rational expressions. Fixes #23623 and #24424. This is a port and small rewrite of what I already had in #24312, re-written using partial fraction decomposition.
- [x] LT: Reduce time taken to build rules.
- [x] LT/ILT: Improve `debug` such that things like `"%s"%(x, )` can be done without being evaluated if debug is not enabled.
- [x] LT: Re-check issue #7219: Implement partial derivatives in LT.
- [x] ILT: Implement more rules useful for all expressions coming from system theory. Most things are already OK, but some simple rules for stuff like `((a**2 + s**2)**(-2)` will reduce the number of calls to `integrate`.
- [x] LT: Improve formulae for trig rules (#24642)
- [x] ILT: Improve inverse transform of rational expressions; make sure `Heaviside(t)` is always used correctly even if integration is involved, e.g., `s/(s+1)**3`. Improve how multiple poles are dealt with. #24728, #24752.
- [x] ILT/LT: code cleanup according to https://peps.python.org/pep-0008/ #24757 
- [x] LT: Make simplify default to False. #24765 
- [x] LT/ILT: Remove all intgral transform errors and re-write all code that would be simpler with the Walrus operator. #24778 
- [x] LT: Continue with #17098: Give LT a dictionary mapping time to frequency functions. #24799
- [x] LT: Solve #25293. LT should remove as many `Heaviside(t)` as possible from the input argument. #25633
- [x] ILT: Solve #25352, #25642
- [x] LT: Deal with piecewise functions by rules. This would already succeed if there were a kind of `.rewrite(Heaviside)` for piecewise functions. the `.args` of the result of `piecewise_exclusive()` would be easily parsable. #25647
- [x] ILT/LT: Rewrite debug output functions such that they can be parsed automatically to assess whether rulesets are complete. #25690
- [x] LT: Fix piecewise functions: they give the correct result, but integrate needlessly. #25693
- [x] Fix #26775
- [ ] Write an "Explanations" document.
- [ ] ILT/LT: Helper function for solving differential equation systems with initial conditions; idea see here: https://github.com/sympy/sympy/issues/28720#issuecomment-3732629181
- [ ] Tidy up test cases, see here: https://github.com/sympy/sympy/pull/26885#issuecomment-2289023655
- [ ] Fix LT with `sqrt(a*/t)`
- [x] Make work plan for the next two steps; progress here: https://github.com/hanspi42/sympy-development-docs/tree/planning/integrals/laplace . Small changes here: #25755
- [ ] Rewrite all pattern matches with the Walrus operator.
- [ ] LT: Complete rules according to Bateman54 and check whether having a prep function in the simple rules is still redundant. Re-write ruleset such that only useful rules are matched.
- [ ] ILT: Complete rules according to Bateman54. Re-write ruleset such that only useful rules are matched. Clean up treatment of `Heaviside(t)`. Implement second part of `test_Y5_Y6()` in `test_wester.py`. #24847 
- [ ] Make it possible for users to inject their own code, #5813
- [ ] LT: Deal with integrals,  #24545
- [ ] LT: Deal with sums, #7177
- [ ] LT/ILT: Move Dummy substitution for simple rules as far out as possible. (https://github.com/sympy/sympy/pull/24579#discussion_r1084446700)
- [ ] LT/ILT: apply to Eq(x, y)
- [ ] LT/ILT: functions for two-sided transform
- [ ] ILT/LT: Sort test cases and check whether everything important is tested.

Discarded tasks:
- LT: Make it possible to use only rules or only integration: #24712 : This would only serve debugging purposes, if at all.
