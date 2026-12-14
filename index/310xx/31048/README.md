# 31048: solveset support for a modular equation with a negative integer exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31048](https://github.com/sympy/sympy/issues/31048) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-11 |
| **Updated** | 2026-11-26 |

## Body

I revisited one of the examples in #30996. After the fix in #31016, `solveset(Mod(2*2**x - 1, 42), x, S.Integers)` returns a `ConditionSet`, leaving the equation unsolved.

I checked this case separately. The only integer solution is `x = -1`. Substituting it gives `2 × ½ − 1 = 0`. I also have a small implementation that checks negative exponents by exact division and detects a cycle of residues for nonnegative exponents.

Would you be open to extending `solveset` to handle this case? I can start by sharing a small regression test.
