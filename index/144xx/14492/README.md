# 14492: over dot is not centered with mpprint() on symbols with subscripts

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14492](https://github.com/sympy/sympy/issues/14492) |
| **State** | open |
| **Labels** | `physics.mechanics`, `printing` |
| **Opened** | 2018-03-13 |
| **Updated** | 2022-03-26 |

## Body

This is probably a superset of https://github.com/sympy/sympy/issues/14425

As stated in the above issue, mpprint does not print dot notation above greek letters.

Additionally, mpprint does not print dot notation above non-basic letters. For example:-

    mpprint(diff(dynamicsymbols('o_1')))

will only print "o_1", without dot notation
