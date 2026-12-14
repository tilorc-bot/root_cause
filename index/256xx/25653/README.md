# 25653: Should `ZZ_n.unify(ZZ)` give ZZ or ZZ_n?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25653](https://github.com/sympy/sympy/issues/25653) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2023-09-08 |
| **Updated** | 2023-09-15 |

## Body

Currently we have:
```python
In [1]: GF(3).unify(ZZ)
Out[1]: ZZ
```
Note firstly that SymPy's GF is incorrectly named (gh-9544) so really what is called `GF(n)` here is what is usually called `Z/(n)` or `Z_n` (the integers mod `n`) rather than a finite field (`F_p` or `F_q`). I will call refer to `Z_n` below but what I mean is the domain currently referred to as `GF(p)` (or `FF(p)`) in SymPy.

I can sort of see the argument that `ZZ` is a "superset" of `ZZ_n` and that usually `unify` chooses a superset. Really though neither `ZZ` nor `ZZ_n` is a superset of each other and `ZZ_n` does not fit in the scheme of sets that are otherwise subsets of the complex numbers (`ZZ`, `QQ`, `RR`, `CC` etc).

Neither `ZZ_n.unify(ZZ) -> ZZ` nor `ZZ_n.unify(ZZ) -> ZZ_n` will always make sense but I would say that if there is an objective criterion that should be used then it is that if we have `A.unify(B) -> C` then there should be natural homomorphisms from `A -> C` and `B -> C` so that arithmetic in either of `A` or `B` maps homorphically to arithmetic in `C`. Whenever `A` is a subset of `B` there will be such a homorphism. In the case of `ZZ_n` and `ZZ` there is a homomorphism from `ZZ -> ZZ_n` but not vice versa so I think that the only sensible result here is `ZZ_n.unify(ZZ) -> ZZ_n`.

We also have this:
```python
In [2]: GF(3).unify(GF(2))
Out[2]: GF(3)
```
In this case there are no nontrivial homomorphisms in any direction because of the different characteristic so this should just be an error.

See also https://github.com/sympy/sympy/issues/19070#issuecomment-609368900 and gh-20327
