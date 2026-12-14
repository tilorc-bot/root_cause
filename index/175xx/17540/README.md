# 17540: Nested subscripts does not work.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17540](https://github.com/sympy/sympy/issues/17540) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2019-08-29 |
| **Updated** | 2019-08-30 |

## Body

This line illustrates the problem:

`
import sympy as sym;

sym.latex(sym.sympify('out_A_B^X^Y'))
`

results in:

`out_{A B}^{X^{Y}}'`

should be similar to how the nested superscript is rendered:

`out_{A_{B}}^{X^{Y}}'`
