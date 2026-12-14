# 24663: PermutationOperator class can't handle higher order permutations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24663](https://github.com/sympy/sympy/issues/24663) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-05 |
| **Updated** | 2023-02-27 |

## Body

The current implementation of PermutationOperator only handles pairwise permutation or permutation of 2 indices. If we're dealing with higher order excitations, we need 'n-order' permutation to simplify the terms. For example, in CCSDT (coupled cluster singles doubles and triples), such an implementation reduces the number of terms of triples from 393 to 46. 

`eqT3 = wicks(NO(Fd(i)*Fd(j)*Fd(k)*F(c)*F(b)*F(a))*eq, simplify_dummies = True, keep_only_fully_contracted = True, simplify_kronecker_deltas = True)`
`eqT3`
`P = PermutationOperator`
`eqT3 = simplify_index_permutations(eqT3, [P(a,b,c), P(i,j,k)])`
`len(Add.make_args(eqT3))`

When I try to obtain the spin-orbital expression for coupled cluster triples, I can't use the permutation operator to simplify the terms (it works for coupled cluster doubles involving pair permutations). It gives the following error.
```---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-16-3cb19ce4be55> in <module>
      2 eqT3
      3 P = PermutationOperator
----> 4 eqT3 = simplify_index_permutations(eqT3, [P(a,b,c), P(i,j,k)])
      5 len(Add.make_args(eqT3))

TypeError: __new__() takes 3 positional arguments but 4 were given 
