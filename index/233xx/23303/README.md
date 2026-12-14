# 23303: Determining whether a certain PermutationGroup is a group?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23303](https://github.com/sympy/sympy/issues/23303) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2022-03-31 |
| **Updated** | 2022-04-01 |

## Body

Good day!

It looks like `PermutationGroup` accepts a number of permutations, and generates the entire group from them ([docs](https://docs.sympy.org/latest/modules/combinatorics/perm_groups.html?highlight=groups)).  

I would like to determine whether a certain _set of permutations_ is a group, - and it seems like the only way to achieve this is to check whether the order of the _generated_ group is equal to the order of my initial _set of permutations_.

```
G = PermutationGroup(a, b, c)
print("Is a group? " + str(G.order() === 3))
```

Is this so by design, am I missing something?
