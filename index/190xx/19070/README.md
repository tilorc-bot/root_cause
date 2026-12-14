# 19070:     bug in poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19070](https://github.com/sympy/sympy/issues/19070) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-04-04 |
| **Updated** | 2020-04-05 |

## Body

`a=Poly(5*x, x, modulus=19)`
`a*2` gives `Poly(10*x, x, domain='ZZ')` which is wrong because the domain becomes `ZZ`.
Moreover `a/2` gives `5*x/2` which loses it's polynomial status.
