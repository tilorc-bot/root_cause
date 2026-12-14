# 28313: Sympy gives a wrong answer to a limit problem, which maybe related to oscillating function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28313](https://github.com/sympy/sympy/issues/28313) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2025-08-12 |
| **Updated** | 2025-08-13 |

## Body

Codes here for a limit problem 
`expr2 = (1+sp.sin(sp.pi * (4 * n ** 2 + 1) ** (1/2)))**n`
`display(expr2)`
`sp.limit(expr2, n, sp.oo)`

Then Sympy tells  `<0, +oo>` which is totally wrong.

This answer is exp(pi/4) factually. Just minus 2n*pi in sin can do.

I guess this is due to oscillating and Sympy failed to deal properly.
