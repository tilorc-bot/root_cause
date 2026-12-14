# 27424: sympy.factorint unreasonably slow on specific inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27424](https://github.com/sympy/sympy/issues/27424) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2025-01-03 |
| **Updated** | 2025-12-21 |

## Body

In Sympy version 1.13.2, calling `sympy.factorint(n, verbose=True)` takes ~180 seconds on my machine to factor the integer

`n = 2020944952270513292896118700011239662562107339425514309019773820116389914458023658364832304`,

while other integers of comparable size take less than 1 second. This integer is not pathological (in fact it is very smooth).

Judging from the verbose output, Sympy first finds the factor
`m = 2**4 * 3**2 * 11**2 * 59 * 571 * 997 * 4691 * 7351 * 15559`
of n via trial division, and then attempts to factor various small cofactors of `n//m` using ECM with unreasonable parameter choices.

Manually calling `sympy.factorint(n//m)` returns almost instantly, as does `sympy.factorint(n, use_ecm=False)`.
