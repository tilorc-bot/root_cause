# 16660: Default transcendental constants in nsimplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16660](https://github.com/sympy/sympy/issues/16660) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-04-15 |
| **Updated** | 2019-04-16 |

## Body

`nsimplify` currently has a `constants` argument which is empty by default to specify the constants that are expected to appear in the target expression. Eg.

```
>>> e = log(pi) / pi
>>> nsimplify(e.evalf(50))
 36437883967590625704958773031616241389170703909861
───────────────────────────────────────────────────
100000000000000000000000000000000000000000000000000
>>> nsimplify(e.evalf(50), constants=[pi])
log(π)
──────
  π   

```


It might be helpful to have a number of transcendental constants (pi, e, ln(2)) that are passed by default to  mpmath's `identify`. However, I'm not sure what the overhead of such a change would be.
