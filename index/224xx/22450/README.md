# 22450: Rational raised to the big power hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22450](https://github.com/sympy/sympy/issues/22450) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2021-11-09 |
| **Updated** | 2021-11-09 |

## Body

`Float('1.3')**6472416997` returns `1.46531015817580e+737488890`

But `Rational(13,10)**6472416997` hangs.
