# 16698: Classes needing LaTeX printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16698](https://github.com/sympy/sympy/issues/16698) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2019-04-20 |
| **Updated** | 2019-08-14 |

## Body

The following classes require a LaTeX printer method

 * [ ]  FreeGroupElement
 * [ ] PermutationGroup
 * [ ] Ordinal (and "all" methods related to it)
 * [ ] Fraction (not a sympy class, but can still be useful, see string printer)
 * [ ] Almost all classes in stats. Most distributions can have a better representation. E.g. Uniform as `U(start, end)`. ProductSpaces etc, not so clear. Here is a list of distributions where most of them have notation information: https://en.wikipedia.org/wiki/Probability_distribution
