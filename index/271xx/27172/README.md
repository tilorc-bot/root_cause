# 27172: Update LaTeX ANTLR Grammar

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27172](https://github.com/sympy/sympy/issues/27172) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2024-10-17 |
| **Updated** | 2024-10-20 |

## Body

It's been two years since the last modification of the LaTeX ANTLR grammar used to parse LaTeX formulas. Currently, it doesn't support multiple equations on the same line, such as `surface = r - r_1 - r_2 = 6.82 - 0.3 - 0.9`, nor does it handle the `\approx` keyword and several other common LaTeX math functions. Do you think it should be updated?
