# 28637: `collector.collected_word` drops permutation data for some words

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28637](https://github.com/sympy/sympy/issues/28637) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2025-11-23 |
| **Updated** | 2026-12-13 |

## Body

`collector.collected_word` drops permutation data for some words
## Description
`collector.collected_word` is supposed to return a collected word representing the same group element as the input. In the polycyclic presentation of `SymmetricGroup(4)`, feeding it certain valid words causes the returned word to represent the identity permutation even though the original word is nontrivial.

```python
from sympy.combinatorics import free_group
from sympy.combinatorics.permutations import Permutation
from sympy.combinatorics.named_groups import SymmetricGroup

G = SymmetricGroup(4)
pc_group = G.polycyclic_group()
collector = pc_group.collector
pcgs = collector.pcgs
F, *gens = free_group(','.join([f'x{i}' for i in range(len(pcgs))]))

word = gens[2] ** -2

def perm_from_word(w):
    perm = Permutation()
    for sym, exp in w.array_form:
        perm *= pcgs[int(sym.name[1:])] ** exp
    return perm

word_perm = perm_from_word(word)
collected = collector.collected_word(word)
col_perm = perm_from_word(collected)

print("word array    :", word.array_form)       # ((x2, -2),)
print("collected array:", collected.array_form) # ()
print("word perm     :", word_perm)             # (3)
print("collected perm:", col_perm)              # ()
assert word_perm == col_perm, "collector dropped permutation information"
```

```
word array    : ((x2, -2),)
collected array: ()
word perm     : (3)
collected perm: ()
Traceback (most recent call last):
  File "/data/src/test.py", line 27, in <module>
    assert word_perm == col_perm, "collector dropped permutation information"
           ^^^^^^^^^^^^^^^^^^^^^
AssertionError: collector dropped permutation information
```

## Sympy versions tested on:
1.14.0

## Operating systems tested on:
Linux
