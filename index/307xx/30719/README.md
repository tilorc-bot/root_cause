# 30719: Centralize EncodedCNF invariants and SAT backend result conventions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30719](https://github.com/sympy/sympy/issues/30719) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-10 |
| **Updated** | 2026-10-12 |

## Body

The changes across four backends in #30715 suggest we should define the boundary between `EncodedCNF` and the solvers more clearly. Otherwise, each new backend has to handle the same special cases.

Following the discussion in https://github.com/sympy/sympy/pull/30715#issuecomment-6099419163, I suggest:

1. **Use one CNF representation.** `EncodedCNF.data` should contain sets of nonzero signed integers: `[]` means True, and an empty clause means False. We should remove the `{0}` encoding entirely.

2. **Handle public result conventions in `satisfiable()`.** The dispatcher should handle trivial True/False cases, including `{True: True}` and the `all_models=True` behavior, before calling a backend.

3. **Normalize clauses centrally and test every backend against the same contract.** Clause insertion should go through `EncodedCNF` rather than directly appending to `.data`. Shared tests should cover True, False, SAT, UNSAT, and model enumeration.

This would keep the representation rules in one place and make adding a backend less error-prone.
