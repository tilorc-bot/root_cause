# 6490: PermutationGroup could use a name -> permutation mapping

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6490](https://github.com/sympy/sympy/issues/6490) |
| **State** | open |
| **Labels** | `Bug`, `combinatorics`, `imported` |
| **Opened** | 2012-09-02 |
| **Updated** | 2021-11-19 |

## Body

```
I would be nice to be able to select a given permutation by some sort of sane name or to provide sane names for what the permutations do. e.g. pgroup is used in Polyhedron, and the permutations have a specify physical meaning and it would be nice to have that info stored with the pgroup as a "key":

PermutationGroup(perms, {0: 'cw from top', 1: 'cw from face', etc...})
```

Original issue for #6490: http://code.google.com/p/sympy/issues/detail?id=3391
Original author: https://code.google.com/u/117933771799683895267/

