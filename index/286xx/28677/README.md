# 28677: `PermutationGroup.coset_rank` / `coset_unrank` mishandle trivial groups.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28677](https://github.com/sympy/sympy/issues/28677) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2025-12-01 |
| **Updated** | 2025-12-08 |

## Body

## Description
For any permutation group whose Schreier–Sims base is empty (e.g. the trivial group), `coset_rank` returns `None` on the identity element, and `coset_unrank(0)` raises `ValueError`. Well, this seems to be part of a larger pattern where trivial groups or identity elements are mishandled in the combinatorics module.

```python
from sympy.combinatorics import Permutation, PermutationGroup

G = PermutationGroup(Permutation([0, 1, 2]))  # order 1
print(G.contains(G.identity))
print(G.coset_rank(G.identity))
G.coset_unrank(0)
```

```
True
None
Traceback (most recent call last):
  File "/data/src/test.py", line 6, in <module>
    G.coset_unrank(0)                    # ValueError: String must not be empty
    ^^^^^^^^^^^^^^^^^
  File "/home/hdd/miniconda3/envs/py312/lib/python3.12/site-packages/sympy/combinatorics/perm_groups.py", line 1333, in coset_unrank
    h = _af_rmuln(*a)
        ^^^^^^^^^^^^^
  File "/home/hdd/miniconda3/envs/py312/lib/python3.12/site-packages/sympy/combinatorics/permutations.py", line 109, in _af_rmuln
    raise ValueError("String must not be empty")
ValueError: String must not be empty
```


## Sympy versions tested on:
1.14.0

## Operating systems tested on:
Linux
