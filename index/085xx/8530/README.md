# 8530: gcd for integer symbols?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8530](https://github.com/sympy/sympy/issues/8530) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-11-27 |
| **Updated** | 2019-03-23 |

## Body

Currently `gcd` has polynomials in mind, and `igcd` works puerly with explicit integers. If I wish to find the greatest common divisor of two integer symbols, such as `n` and `factorial(n)`, I think that I'm left with no solution.

