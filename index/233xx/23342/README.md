# 23342: method to see if two matrices are permutations of each other

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23342](https://github.com/sympy/sympy/issues/23342) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-04-09 |
| **Updated** | 2022-04-24 |

## Body

If the multiset of two matrices are the same and all the multisets of the row sums and column sums are the same value, they might be permutations of each other. I am not aware of a way in SymPy to test for this. The following [was a method that didn't work].

A related answer to how many unique (except for permutations) nxm matrices can be made with items 0 through k (with repeats allowed) is given [here](https://math.stackexchange.com/a/2185854/122921). e.g. a 2x2 matrix with items from {0,1} can be made 7 ways: 
```[
[[0,0],[0,0]],
[[0,0],[0,1]],
[[0,0],[1,1]],
[[0,1],[0,1]],
[[0,1],[1,0]],
[[0,1],[1,1]],
[[1,1],[1,1]]
]```

