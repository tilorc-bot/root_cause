# 18525: Permutation group triple product property

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18525](https://github.com/sympy/sympy/issues/18525) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2020-01-31 |
| **Updated** | 2020-02-06 |

## Body

My attempt to see the actual code of coppersmith-winograd algorithm seems like in vain, but I see that they had discovered some useful properties for group theory, like triple product property.
https://en.wikipedia.org/wiki/Triple_product_property

I'd present a naive way of computing here, and see if anyone else here wants to implement this stuff to permutation groups.

```python3
def satisfies_triple_product_property(G, G1, G2, G3):
    """Checks if the permutation groups satisfies the triple product property
    
    References
    ==========
    
    .. [1] https://en.wikipedia.org/wiki/Triple_product_property
    """
    if not G1.is_subgroup(G):
        return False
    if not G2.is_subgroup(G):
        return False
    if not G3.is_subgroup(G):
        return False
    
    G1_elems = set(G1.generate())
    G2_elems = set(G2.generate())
    G3_elems = set(G3.generate())
    
    for g1 in G1_elems:
        for g2 in G2_elems:
            for g3 in G3_elems:
                if (g1*g2*g3).is_identity:
                    if not g1.is_identity:
                        return False
                    if not g2.is_identity:
                        return False
                    if not g3.is_identity:
                        return False
    return True

G = AbelianGroup(2, 2, 2)
G1 = PermutationGroup(Permutation(0, 1, size=6))
G2 = PermutationGroup(Permutation(2, 3, size=6))
G3 = PermutationGroup(Permutation(4, 5, size=6))

satisfies_triple_product_property(G, G1, G2, G3)
```
