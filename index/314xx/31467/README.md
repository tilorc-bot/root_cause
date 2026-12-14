# 31467: Bug: Pow._eval_Mod() raises TypeError for symbolic integer modulus with unevaluated power exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31467](https://github.com/sympy/sympy/issues/31467) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-01 |
| **Updated** | 2026-12-01 |

## Body

**Description**:
I encountered an unexpected TypeError when evaluating the modulo of an unevaluated nested power with a symbolic integer modulus.

The issue appears to originate in Pow._eval_Mod() in sympy/core/power.py, where the implementation attempts to convert the modulus to a Python integer without verifying that it is a concrete integer.

**Reproduction**:
```
from sympy import symbols, Pow, Mod

n = symbols('n', integer=True, positive=True)
expr = Pow(2, Pow(2, 3, evaluate=False), evaluate=False)

print(Mod(expr, n))
```

It raises the following error-:
`TypeError: Cannot convert symbols to int`

**Cause**:
In sympy/core/power.py, Pow._eval_Mod() checks whether the exponent is an integer-valued number, then calls int(q).bit_length(). However, q can be a symbolic integer, which cannot be converted to a Python int.

**Proposed approach:**
Guard the optimization so it only runs when the modulus is a concrete integer, for example by checking q.is_Integer.

**Files involved:**
sympy/core/power.py — fix the modulus check.
sympy/core/mod.py — involved in the evaluation path.
sympy/core/tests/test_power.py — add a regression test for symbolic moduli.

Would like to open a PR for the same!
