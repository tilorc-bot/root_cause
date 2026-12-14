# 13649: Documentation: In which sense is simplified dnf minimal?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13649](https://github.com/sympy/sympy/issues/13649) |
| **State** | open |
| **Labels** | `Documentation`, `logic` |
| **Opened** | 2017-11-29 |
| **Updated** | 2019-03-03 |

## Body

I run `sympy.logic.boolalg.to_dnf(expr, simplify=True)` to get the simplest dnf formula for expr. However, the documentation does not tell in which sense is the resulting formula minimal. There are more conceivable minimization criteria which may yield different results, e.g. 

- simply the total number of literals (not preferable for me)
- the total number of literals when the number of terms is minimized first 
- the maximal number of literals in a term when the number of terms is minimized first 
I would like to know and the documentation should be updated.
