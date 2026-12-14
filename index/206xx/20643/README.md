# 20643: Overhaul of the stats module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20643](https://github.com/sympy/sympy/issues/20643) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-12-22 |
| **Updated** | 2021-02-16 |

## Body

The _stats_ module is about 10 years old and has been expanded a lot in the last 2 years, with contributions from many authors.

The code complexity keeps getting more and more tangled, so it's time to review the class structure and design of the _stats_ module in order to clean up the code, before it gets even more intricated.

This issue is meant to collect possible proposals in order to clean up the code (just cleaning up and keeping the existing functionality, no new features here).

Some examples:

1. Type instability in subclasses of `PSpace`: `FinitePSpace` accepts `(domain, set)` as parameters, while `ContinuousPSpace` accepts `(symbol, set)` as parameters. This is a design flaw dating back 10 years, which has never been corrected.
2. Computation of integrals/summations is sometimes implemented in subclasses of `RandomDomain`, sometimes in subclasses of `PSpace`. Is that a consistent approach?
3. Indexed random variables are sometimes represented with `Indexed`, sometimes with `RandomIndexedSymbol`. Should we rather use only one class?
4. `RandomIndexedSymbol` subclasses `RandomSymbol` but changes the types of the parameters. Usually in SymPy when you define a subclass, you should keep the same parameters of the superclass in the constructor (only difference allowed in adding new parameters at the end of the parameter list).
5. Do we need the class structure distringuishing single/multivariate and finite/discrete/continuous to be replicated as subclasses of `RandomDomain`, `PSpace` and `Distribution`? Wouldn't it be simpler to just subclass `Distribution` and implement all the logic there? This also complicates the way multivariate RVs work. Maybe we should rather use generic `RandomDomain` classes to keep track of finite/discrete/continuous RVs and the integration/summation limits?
6. Finite and discrete distributions implement `.pdf`. It would make more sense to call it `.pmf`, as it is more consistent with the usual terminology. `.pdf` is OK for finite/discrete distributions if we use `DiracDelta`.
7. Mark every returned type and enforce static typecheck with `mypy`. This will make the code more consistent and type-stable. Another way is to add `assert isinstance(...)` in the code, to make sure the types are consistent at runtime. Python allows to much freedom when writing the code and may end up making everything messy.
8. Should `PSpace` be redesigned in order to keep track of the dependencies in case of transformations/simplifications of random expressions?
9. How to deal with multivariate domains involving multiple random variables? SymPy is currently unable to reduce equations/inequalities involving multiple variables.
10. Random symbols deriving from the same underlying probability space should be sampled the same way. Suppose `N` is normal and `LN` is log-normal equivalent to `exp(N)`, then `sampe(exp(N), seed=42)` should return the same value as `sample(LN, seed=42)`.
