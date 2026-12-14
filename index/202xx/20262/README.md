# 20262: Converting Boolean formulas to Boolean polynomials (Zhegalkin polynomials)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20262](https://github.com/sympy/sympy/issues/20262) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2020-10-14 |
| **Updated** | 2025-06-03 |

## Body

Does [sympy.logic](https://docs.sympy.org/latest/modules/logic.html) have a method to convert Boolean expressions to Boolean polynomials?

If sympy.logic doesn't have this feature yet, then it could easily be implemented using [these substitution rules](https://math.stackexchange.com/a/3293627/32826).

For instance, `¬a ∧ ¬b` would be equivalent to `(1-a)*(1-b)`.
