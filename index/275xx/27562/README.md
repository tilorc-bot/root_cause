# 27562: "cannot determine truth value of Relational" when using solveset on a modulus with containing variables other than the one being solved for

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27562](https://github.com/sympy/sympy/issues/27562) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-07 |
| **Updated** | 2025-02-07 |

## Body

Example:

```
import sympy
x, y = sympy.symbols("x y")
sympy.solveset(sympy.Eq(sympy.Mod(x + y, 2), 0), y, domain=sympy.S.Integers)```
