# 18316: Standardize permutations in matrix decompositions with PermutationMatrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18316](https://github.com/sympy/sympy/issues/18316) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-01-12 |
| **Updated** | 2020-01-12 |

## Body

`LUdecomposition`, `LUdecomposition_Simple`, `LUdecompositionFF` are using inconsistent and obsolete permutation notations (`list` and explicit `Matrix`).

As `PermutationMatrix` is introduced now, it should be better than anything that were done before. And I think that every new matrix decomposition methods should use `PermutationMatrix` instead of defining things in obscure ways.

But if the old designs were already there, it may have to go the deprecation cycles, since it can change a lot of ways how the class can be used for.

The way I'd suggest is:
1. Add a new keyword `perm_class` and add a new easy behavior temporarily to cast the permutation to different objects like `list` and `Matrix`, for keeping the old code.
  And then the deprecation warning can be raised for the specifications like `list` and `Matrix`
2. If 1 is resolved, then the `perm_class` keyword should also be deprecated from the 

If this looks okay for you, I may work on this swiftly.
