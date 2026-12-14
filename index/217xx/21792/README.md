# 21792: parse_expr function_exponentiation issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21792](https://github.com/sympy/sympy/issues/21792) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2021-07-28 |
| **Updated** | 2021-07-28 |

## Body

`transformations = standard_transformations + (convert_xor, implicit_multiplication_application)`
`parse_expr('cos^(x)(x)', transformations=transformations)` works well
`parse_expr('cos^(2x)(x)', transformations=transformations))` raises error
