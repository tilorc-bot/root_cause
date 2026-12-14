# 17541: parse_expr fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17541](https://github.com/sympy/sympy/issues/17541) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-08-29 |
| **Updated** | 2019-08-30 |

## Body

`parse_expr('sqrt 8x (x-2)', transformations=standard_transformations + (convert_xor, implicit_multiplication_application, rationalize))` raises invalid syntax `sqrt (Integer (8 )*Symbol ('x' )*()Symbol ('x' )-Integer (2 ))`

How can I make it parse like `sqrt(8*x)*(x-2)`
