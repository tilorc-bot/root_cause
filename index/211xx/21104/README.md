# 21104: Non-Prime Finite Fields

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21104](https://github.com/sympy/sympy/issues/21104) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-03-16 |
| **Updated** | 2022-06-24 |

## Body

According to #9544 sympy still doesn't support finite fields of the form GF(p^m). I need to factorise and divide polynomials over GF(2^m). Would writing my own domain (or any other such hack) allow me to call existing functions for those? 
