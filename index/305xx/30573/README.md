# 30573: Please add Espresso algorithm in sympy.logic.boolalg

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30573](https://github.com/sympy/sympy/issues/30573) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-24 |
| **Updated** | 2026-09-24 |

## Body

For the project I am doing, I might need to minimize 7-15 Boolean variables at a time. [[Here is the exact code](https://github.com/BandhanPramanik/taravinyas-sympy/blob/main/bengali%2Fbengali-consonants.py). Note Line 37.]

`sympy.logic.boolalg.simplify_logic()` uses QM and is amazing, however, the delay becomes excruciating as we deal with an expression of 10 variables. It takes atleast one minute to complete `simplify_logic()` in those cases.

It would be genuinely great if Espresso is considered.
