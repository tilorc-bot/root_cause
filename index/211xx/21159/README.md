# 21159: Incorrect latex with Float and Pow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21159](https://github.com/sympy/sympy/issues/21159) |
| **State** | open |
| **Labels** | `printing.latex`, `unevaluated` |
| **Opened** | 2021-03-24 |
| **Updated** | 2024-11-20 |

## Body

`latex(Pow(Float(0.00000000000005), 2, evaluate=False))` outputs `5.0 \cdot 10^{-14}^{2}`, which is incorrect: `Double exponent: use braces to clarify`.
