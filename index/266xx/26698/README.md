# 26698: Intersection of PermutationGroups

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26698](https://github.com/sympy/sympy/issues/26698) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2024-06-12 |
| **Updated** | 2024-06-12 |

## Body

It seems there's an easy way to compute `G∩H = G.subgroup_search(H.contains)` on two PermutationGroups.

Would it make sense to implement `__and__` with this function. It should satisfy `(G & H).elements == G.elements & H.elements`.

The benefit would be that it's not clear what the best algorithm for group intersections actually is.
But according to Section 4.6.6 of "Handbook of Computational Group Theory" by Holt, Eick and O'Brien (see also https://math.stackexchange.com/questions/4931631 ) the best method indeeds seems to be using subgroup_search.

One thing I'm not sure about is whether it could be speed up more by e.g. doing
```
base, strong_gens = G.schreier_sims_incremental()
G.subgroup_search(H.contains, base, strong_gens)
```
or adding "tests" functions like in the `group.centralizer` method, which also uses subgroup_search.
